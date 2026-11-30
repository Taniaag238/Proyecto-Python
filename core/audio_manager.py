from pathlib import Path
from PySide6.QtCore import QObject,QUrl
from PySide6.QtMultimedia import QSoundEffect,QMediaPlayer,QAudioOutput

class AudioManager(QObject):
    def __init__(self,parent=None):
        super().__init__(parent)
        self.root=Path(__file__).resolve().parents[1]/'assets'/'audio'
        self.loops={}; self.volume=.65; self.muted=False; self.queue=[]; self.active=False
        self.output=QAudioOutput(self); self.player=QMediaPlayer(self); self.player.setAudioOutput(self.output)
        self.player.mediaStatusChanged.connect(self.status); self.player.errorOccurred.connect(lambda *_:self.next())
        self.update_volume()
    def update_volume(self):
        v=0 if self.muted else self.volume
        self.output.setVolume(v*.85)
        for sound in self.loops.values(): sound.setVolume(v*.22)
    def set_volume(self,value):
        self.volume=value/100; self.update_volume()
    def mute(self,value):
        self.muted=value; self.update_volume()
    def ambience(self,names):
        for name in list(self.loops):
            if name not in names:
                sound=self.loops.pop(name); sound.stop(); sound.deleteLater()
        for name in names:
            path=self.root/'ambience'/(name+'.wav')
            if name not in self.loops and path.is_file():
                sound=QSoundEffect(self); sound.setSource(QUrl.fromLocalFile(str(path))); sound.setLoopCount(QSoundEffect.Infinite.value); self.loops[name]=sound; sound.setVolume(0 if self.muted else self.volume*.22); sound.play()
    def play(self,names):
        self.skip(); self.queue=list(names); self.next()
    def next(self):
        while self.queue:
            name=self.queue.pop(0)
            for folder in ('effects','recordings'):
                path=self.root/folder/(name+'.wav')
                if path.is_file():
                    self.active=True; self.player.setSource(QUrl.fromLocalFile(str(path))); self.player.play(); return
        self.active=False
    def status(self,status):
        if status==QMediaPlayer.MediaStatus.EndOfMedia: self.next()
    def busy(self):
        return self.active and not self.muted
    def skip(self):
        self.queue=[]; self.active=False; self.player.stop()
    def stop(self):
        self.skip(); self.ambience([])
