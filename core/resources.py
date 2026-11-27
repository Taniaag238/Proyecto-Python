"""Resource selection; decision indices are zero based."""
BACKGROUNDS=['cabin_computer']*6+['cabin_kitchen']*3+['cabin_computer','cabin_living_room','cabin_bedroom','cabin_hallway','cabin_basement','cabin_living_room','cabin_living_room','cabin_kitchen','cabin_living_room','cabin_living_room','cabin_living_room','cabin_living_room','cabin_exterior','cabin_living_room','cabin_living_room','cabin_hallway','cabin_living_room','cabin_stairs','cabin_tv','cabin_tv','cabin_tv','cabin_exterior']
def resources(s):
    n=s.indice; o=s.historial[-1]['opcion'] if s.pendiente else -1
    dark=n>=22 and not s.generador_encendido
    if n>=30:
        bg='cabin_living_room'
        if n==30 and o in (0,1): bg='cabin_exterior'
        if n==31 and 'inspeccion_entrada' not in s.flags: bg='road_landslide'
        if n==32: bg='forest_red_light'
        if n==40: bg='basement_stairs'
        if 41<=n<=45: bg='basement_documents' if n==42 else 'basement_interior'
        if 46<=n<=55: bg='basement_terminal'
        if n==56: bg='cabin_window_shadow'
        if n in (57,58): bg='cabin_front_door_dark'
        if n==59: bg='cabin_living_room'
        if n==59 and 'bateria_desconectada' in s.flags: bg='cabin_tv'
        loops=['cabin_ambience','rain_heavy']
        if bg in ('cabin_exterior','road_landslide','forest_red_light'): loops=['forest_wind','rain_heavy']
        if 40<=n<=55: loops=['basement_ambience']
        if 47<=n<=55 or (n==46 and o>=0):
            if not (n==55 and o==1): loops.append('terminal_hum')
        if 47<=n<=54 and not (n==50 and o==2) and 'altavoz_silenciado' not in s.flags: loops.append('radio_static')
        if s.generador_encendido and not 40<=n<=55: loops.append('generator')
        events=[]
        if o<0:
            events={30:['landslide','miguel_echo'],47:['channel_lock'],48:['operator_first'],49:['operator_identification'],50:['operator_1998'],51:['operator_elena'],52:['elena_warning'],53:['terminal_miguel'],57:['three_knocks'],58:['lorenzo_echo'],59:['terminal_final_tone']}.get(n,[])
        else:
            events={ (46,0):['terminal_start'],(46,1):['terminal_start'],(46,2):['terminal_start'],(50,1):['radio_interference'],(51,0):['operator_elena_repeat'],(54,0):['hidden_voice']}.get((n,o),[])
        if n==51 and o<0 and 'receptor_interrumpido' in s.flags:
            events=['terminal_start',*events]
        if n==53 and 'altavoz_silenciado' in s.flags:
            events=[]
        # New backgrounds already depict nighttime or dim interiors.
        return bg,dark and bg=='cabin_living_room',loops,events
    bg=BACKGROUNDS[n]
    if n==11 and o in (1,2): bg='cabin_stairs'
    if n==23 and o==0: bg='generator_shed'
    if n==21: bg='cabin_living_room'
    if n==26 and o==2: bg='cabin_living_room'
    if n==30: bg='cabin_living_room'
    if n==23 and o==0: dark=False
    loops=['cabin_ambience']
    if bg in ('cabin_exterior','generator_shed'): loops=['forest_wind']
    if n<6 or (n==9 and s.estado_computadora=='encendida'): loops.append('computer_hum')
    if 17<=n<=20: loops.append('rain_light')
    if n>=21: loops.append('rain_heavy')
    if n>=23 and s.generador_encendido: loops.append('generator')
    if n==25 and o!=2: loops.append('radio_static')
    if 27<=n<=29: loops.append('tv_static')
    events=[]
    if o<0:
        events={4:['prueba_04'],5:['terminal_alert'],21:['thunder'],22:['power_outage','whisper_miguel'],24:['tania_echo'],26:['footsteps'],27:['tv_glitch'],28:(['tv_glitch'] if 'prediccion_alterada' in s.flags else ['glass_break','tv_glitch']),29:['emergency_alert'],30:['landslide','miguel_echo']}.get(n,[])
    else:
        if n<6 or n==9: events.append('computer_click')
        if (n==1 and o==2) or (n==2 and o==0): events.append('computer_error')
        if n==4 and o==0: events.append('prueba_04_replay')
        if n==13 and o==2: events.append('door_rattle')
        if n==23 and o==0: events.append('generator_start')
        if n==24 and o==2: events.append('miguel_imitation')
        if n==25 and o in (0,1): events.append(['radio_warning','radio_protocol'][o])
        if n==27 and o==2: events.append('tv_glitch')
        if n==25 and o==0 and 'protocolo_emergencia_v13' in s.evidencias: events.append('radio_extra')
        if n==25 and o==0 and s.exposicion>=20: events.append('whisper_miguel')
        if n==22 and o==2 and 'eco_respondido' in s.flags: events.append('eco_pregunta')
        if n in (24,28) and o in ((2,) if n==24 else (0,)) and 'eco_respondido' in s.flags: events.append('eco_gracias')
    return bg,dark,loops,events
