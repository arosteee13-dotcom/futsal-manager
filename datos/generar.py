#!/usr/bin/env python3
"""Genera datos/futsal.json (formato importable por el juego) con plantillas ficticias.
Escudos: deja imágenes en datos/escudos/<id>.png|jpg|svg|webp y vuelve a ejecutar."""
import base64, json, mimetypes, pathlib, random, time

D = pathlib.Path(__file__).parent
CLUBES = [  # id, nombre, color1, color2, valoración, puntos
 ('illes-balears-palma-futsal','Illes Balears Palma Futsal','#84bd00','#101820',82,30),
 ('barca-a','Barça A','#004d98','#a50044',82,23),
 ('jaen-paraiso-interior-fs','Jaén Paraíso Interior FS','#ffcd00','#0033a0',78,22),
 ('o-parrulo-ferrol-fs','O Parrulo Ferrol FS','#ffffff','#00529f',71,20),
 ('inter-jp-financial','Inter JP Financial','#2e7d46','#ffffff',78,19),
 ('sur-seeds-el-ejido-fs','Sur Seeds El Ejido FS','#5bc2e7','#00205b',70,16),
 ('quesos-el-hidalgo-manzanares-fs','Quesos El Hidalgo Manzanares FS','#005eb8','#ffffff',71,15),
 ('elpozo-murcia-costa-calida','ElPozo Murcia Costa Cálida','#d50032','#ffffff',79,14),
 ('servigroup-peniscola','Servigroup Peñíscola','#002d72','#ffffff',71,13),
 ('vina-albali-valdepenas','Viña Albali Valdepeñas','#004b87','#ffffff',74,13),
 ('jimbee-cartagena-costa-calida','Jimbee Cartagena Costa Cálida','#da291c','#ffffff',80,13),
 ('cordoba-patrimonio-de-la-humanidad','Córdoba Patrimonio de la Humanidad','#ffffff','#008b45',70,8),
 ('noia-portus-apostoli','Noia Portus Apostoli','#ffffff','#003da5',68,7),
 ('ca-osasuna-magna','CA Osasuna Magna','#00843d','#d22630',72,6),
 ('catgas-energia-a','Catgas Energía A','#ffffff','#0055a5',67,5),
 ('wanapix','Wanapix','#ffffff','#0033a0',66,1),
]
# presupuesto anual aproximado en millones de euros (minimo, maximo); la clave es el comienzo del id
PRESUPUESTOS = {'barca': (5.5, 6), 'inter': (2.8, 3.2), 'elpozo': (2.5, 3), 'jimbee': (2.2, 2.6), 'illes': (1.8, 2.2),
 'jaen': (1.5, 1.8), 'vina': (1.2, 1.5), 'catgas': (1, 1.3), 'ca-osasuna': (0.9, 1.1), 'cordoba': (0.8, 1),
 'quesos': (0.7, 0.9), 'noia': (0.65, 0.85), 'servigroup': (0.6, 0.8), 'o-parrulo': (0.55, 0.75),
 'wanapix': (0.55, 0.75), 'sur-seeds': (0.45, 0.65)}
def presupuesto(cid):
    a, b = next(v for k, v in PRESUPUESTOS.items() if cid.startswith(k))
    return {'presupuesto': round((a + b) / 2, 3), 'presupuesto_rango': [a, b]}
# equipaciones; la clave es el comienzo del id
# (camiseta, detalle, pantalon, medias, patron) de la 1a, (camiseta, detalle) de la 2a, (portero, alternativa)
B, N = '#ffffff', '#111111'
EQUIPACIONES = {
 'barca': (('#004d98','#a50044','#004d98','#004d98','blaugrana'), ('#3fc1c4','#1b2250','rayo'), ('#ff7a1a','#39ff14')),
 'catgas': ((B,'#0a1f44',B,B,'catgas1'), ('#e0202a',B,'catgas2'), ('#e0202a','#f2ff00')),
 'cordoba': ((B,'#1d7a45',B,B,'cordoba1'), ('#8e1537',B,'cordoba2'), ('#5bc2e7','#ff7a1a')),
 'sur-seeds': (('#5bc2e7','#00205b','#00205b','#5bc2e7','plain'), ('#00205b','#5bc2e7'), ('#e0202a','#a4e400')),
 'elpozo': (('#ffffff','#d9d9de','#ffffff','#ffffff','jamon'), ('#141416','#33343a','jamon'), ('#39ff14',N)),
 'inter': (('#2e7d46',B,'#2e7d46','#2e7d46','ribete'), (B,'#2e7d46','ribete'), ('#ffd400','#ff7a1a')),
 'jaen': (('#ffd60a','#0a8a3c','#ffd60a','#ffd60a','jaen1'), ('#f79ac0','#1a1a1f','jaen2'), ('#7a2a9c','#39ff14')),
 'jimbee': (('#e0231c',B,'#e0231c','#e0231c','jimbee1'), ('#0f6b3c','#d8f51f','jimbee2'), ('#ffd400','#5bc2e7')),
 'quesos': (('#005eb8',B,'#005eb8','#005eb8','plain'), (B,'#005eb8'), (N,'#39ff14')),
 'noia': ((B,'#d4a514',B,B,'noia1'), ('#d81e2c','#151515','noia2'), ('#e5007e','#ffd400')),
 'o-parrulo': ((B,'#c9a24a',B,B,'parrulo1'), ('#0b1636','#c9a24a','parrulo2'), (N,'#1f9d55')),
 'ca-osasuna': (('#3caa4a','#1d7a30','#3caa4a','#3caa4a','osasuna1'), ('#d91f26','#14204a','osasuna2','#14204a','#151515'), ('#5bc2e7','#ffd400')),
 'illes': (('#8ed13c','#6e3a96','#8ed13c','#8ed13c','palma2'), ('#6e3a96','#6cc04a','palma1'), ('#1d4ed8','#ff7a1a')),
 'servigroup': (('#1552c8','#0d1b52','#0d1b52','#1552c8','pen1'), ('#ffd60a','#b9bcc2','pen2'), ('#e0202a','#f2ff00')),
 'vina': (('#0a66c8',B,'#0a66c8','#0a66c8','vina1'), (B,'#c8231e','vina2'), ('#ffd400','#39ff14')),
 'wanapix': ((B,'#5b86d6',B,B,'wanapix1'), ('#d8141c','#121214','wanapix2','#121214','#121214'), ('#ff7a1a','#0033a0')),
}
def equipaciones(cid):
    k, (a, b, g) = next((k, v) for k, v in EQUIPACIONES.items() if cid.startswith(k))
    e = {'primera': {'s': a[0], 't': a[1], 'sh': a[2], 'so': a[3], 'pat': a[4]},
         'segunda': {'s': b[0], 't': b[1], 'sh': b[3] if len(b) > 3 else b[0], 'so': b[4] if len(b) > 4 else b[0], 'pat': b[2] if len(b) > 2 else 'plain'},
         'portero': list(g)}
    if k == 'illes':
        e['tercera'] = {'s': '#ffd400', 't': '#101820', 'sh': '#ffd400', 'so': '#ffd400', 'pat': 'plain'}
    return {'equipaciones': e}
# id: (nombre corto, siglas)
CORTOS = {
 'illes-balears-palma-futsal': ('Palma Futsal','PAL'),
 'barca-a': ('Barça','BAR'),
 'jaen-paraiso-interior-fs': ('Jaén FS','JAE'),
 'o-parrulo-ferrol-fs': ('O Parrulo','OPF'),
 'inter-jp-financial': ('Inter FS','INT'),
 'sur-seeds-el-ejido-fs': ('El Ejido','EJI'),
 'quesos-el-hidalgo-manzanares-fs': ('Manzanares','MAN'),
 'elpozo-murcia-costa-calida': ('ElPozo Murcia','MUR'),
 'servigroup-peniscola': ('Peñíscola','PEÑ'),
 'vina-albali-valdepenas': ('Valdepeñas','VAL'),
 'jimbee-cartagena-costa-calida': ('Jimbee Cartagena','CAR'),
 'cordoba-patrimonio-de-la-humanidad': ('Córdoba Futsal','COR'),
 'noia-portus-apostoli': ('Noia','NOI'),
 'ca-osasuna-magna': ('Osasuna Magna','OSA'),
 'catgas-energia-a': ('Catgas','CAT'),
 'wanapix': ('Wanapix','WAN'),
}
NOMBRES = 'Adrián Álex Álvaro Bruno Carlos César Dani David Diego Eric Fran Gonzalo Hugo Iker Iván Javi Jorge Marc Mario Miguel Nacho Nico Óscar Pablo Pol Raúl Rubén Saúl Sergio Víctor'.split()
APELLIDOS = 'Aguado Alarcón Barrero Bellido Cabrera Calvo Cuesta Domínguez Escudero Ferrer Gallego Garrido Herranz Ibáñez Lorente Luque Marín Montero Navas Olmedo Pardo Quintana Redondo Rivas Robledo Salas Segura Soler Tejero Urbano Valero Vidal Villalba Zamora'.split()
def puestos(r):
    # 13 jugadores fijos: 2 porteros, 3 cierres, 5 alas, 3 pivots
    n = [2, 3, 5, 3]
    return [('POR','GK')]*n[0] + [('CIE','DF')]*n[1] + [('ALA','MF')]*n[2] + [('PIV','FW')]*n[3]

LOGOS = {
 'illes-balears-palma-futsal': 'https://cdn.resfu.com/img_data/equipos/3092.png?size=120x&lossy=1',
 'barca-a': 'https://cdn.resfu.com/img_data/equipos/1041.png?size=120x&lossy=1',
 'jaen-paraiso-interior-fs': 'https://cdn.resfu.com/img_data/equipos/3219.png?size=120x&lossy=1',
 'o-parrulo-ferrol-fs': 'https://cdn.resfu.com/img_data/equipos/3193.png?size=120x&lossy=1',
 'inter-jp-financial': 'https://cdn.resfu.com/img_data/equipos/3093.png?size=120x&lossy=1',
 'sur-seeds-el-ejido-fs': 'https://cdn.resfu.com/img_data/equipos/69694.png?size=120x&lossy=1',
 'quesos-el-hidalgo-manzanares-fs': 'https://cdn.resfu.com/img_data/equipos/5203.png?size=120x&lossy=1',
 'elpozo-murcia-costa-calida': 'https://cdn.resfu.com/img_data/equipos/4146.png?size=120x&lossy=1',
 'servigroup-peniscola': 'https://cdn.resfu.com/img_data/equipos/5208.png?size=120x&lossy=1',
 'vina-albali-valdepenas': 'https://cdn.resfu.com/img_data/equipos/22225.png?size=120x&lossy=1',
 'jimbee-cartagena-costa-calida': 'https://cdn.resfu.com/img_data/equipos/14228.png?size=120x&lossy=1',
 'cordoba-patrimonio-de-la-humanidad': 'https://cdn.resfu.com/img_data/equipos/83478.png?size=120x&lossy=1',
 'noia-portus-apostoli': 'https://cdn.resfu.com/img_data/equipos/7970.png?size=120x&lossy=1',
 'ca-osasuna-magna': 'https://cdn.resfu.com/img_data/equipos/2603.png?size=120x&lossy=1',
 'catgas-energia-a': 'https://cdn.resfu.com/img_data/equipos/3082.png?size=120x&lossy=1',
 'wanapix': 'https://cdn.resfu.com/img_data/equipos/3096.png?size=120x&lossy=1',
}

# id: (pista, localidad, aforo aproximado)
PISTAS = {
 'illes-balears-palma-futsal': ("Palau Municipal d'Esports Son Moix", 'Palma de Mallorca', 3860),
 'barca-a': ('Palau Blaugrana', 'Barcelona', 7500),
 'jaen-paraiso-interior-fs': ('Palacio de Deportes Olivo Arena', 'Jaén', 6580),
 'o-parrulo-ferrol-fs': ('Polideportivo Municipal de A Malata', 'Ferrol', 4200),
 'inter-jp-financial': ('Pabellón Municipal Jorge Garbajosa', 'Torrejón de Ardoz', 3136),
 'sur-seeds-el-ejido-fs': ('Pabellón Municipal de Deportes de El Ejido', 'El Ejido', 2000),
 'quesos-el-hidalgo-manzanares-fs': ('Manzanares Arena', 'Manzanares', 1800),
 'elpozo-murcia-costa-calida': ('Palacio de los Deportes de Murcia', 'Murcia', 7450),
 'servigroup-peniscola': ('Pabellón Municipal Juan Vizcarro', 'Peñíscola', 1050),
 'vina-albali-valdepenas': ('Pabellón Municipal Virgen de la Cabeza', 'Valdepeñas', 2000),
 'jimbee-cartagena-costa-calida': ('Palacio de los Deportes de Cartagena', 'Cartagena', 4815),
 'cordoba-patrimonio-de-la-humanidad': ('Palacio Municipal de Deportes Vista Alegre', 'Córdoba', 3500),
 'noia-portus-apostoli': ('Pabellón Municipal Agustín Mourís', 'Noia', 770),
 'ca-osasuna-magna': ('Pabellón Anaitasuna', 'Pamplona', 2500),
 'catgas-energia-a': ('Pavelló Nou', 'Santa Coloma de Gramenet', 1500),
 'wanapix': ('Pabellón Siglo XXI', 'Zaragoza', 2780),
}

# Reglas Liga Prime Futsal (texto facilitado por el usuario; por fases: solo 'torneos' está implementado)
REGLAS = {
  'finanzas': {'ingresos_pct': {'patrocinios': [50, 60], 'subvenciones': [20, 30], 'abonos_taquilla': [8, 12], 'television': [5, 8], 'premios_merchandising': 5},
               'gastos_pct': {'salarios_y_cuerpo_tecnico': [65, 75], 'viajes': [10, 15], 'federacion_arbitrajes': [5, 8], 'pabellon': [3, 5], 'material_medicos': [3, 5]},
               'abono_eur': [60, 150], 'entrada_eur': [10, 25], 'television_eur': [50000, 100000], 'viajes_temporada_eur': [80000, 150000], 'traspaso_estrella_eur': [30000, 200000]},
 'torneos': 'apertura-clausura',
 'copa': {'directos_apertura': 6, 'desde_previa': 2, 'partido_unico': True, 'prorroga_solo_final': True},
 'playoffs': {'equipos': 8, 'al_mejor_de': 3},
 'supercopa': ['campeon_playoffs', 'campeon_apertura', 'campeon_clausura', 'campeon_copa'],
 'ascensos': {'directos': 1, 'playoff': [2, 5], 'al_mejor_de': 3, 'filiales': False},
 'descensos': 2,
 'plantilla': {'min': 12, 'max': 15, 'filiales_convocables': 2,
               'reparto_habitual': {'total': [13, 15], 'POR': [2, 3], 'CIE': [2, 3], 'ALA': [6, 8], 'PIV': [2, 3]}},
 'convocatoria': {'max': 14, 'en_pista': 5, 'porteros_en_pista': 1, 'banquillo': 9, 'cambios': 'volantes_ilimitados'},
}

# La primera es la principal. Lo habitual: 2-3 posiciones; algún perfil puro y algún universal.
def posiciones(p, r):
    if p == 'POR': return ['POR']
    otras = {'CIE': ['ALA', 'PIV'], 'ALA': r.sample(['CIE', 'PIV'], 2), 'PIV': ['ALA', 'CIE']}[p]
    extra = r.choices([0, 1, 2], weights=[15, 55, 30])[0]
    return [p] + otras[:extra]

def escudo(i):
    for f in sorted((D/'escudos').glob(i+'.*')):
        t = mimetypes.guess_type(f.name)[0] or 'image/png'
        return f'data:{t};base64,' + base64.b64encode(f.read_bytes()).decode()
    return None

# plantillas reales (clave: comienzo del id)
# dorsal, nombre, posiciones, pie, edad, media, potencial, valor (€), sueldo anual (€), atributos
# atributos porteros: REF COL MAN SAL SAQ PIE; pista: RIT TIR PAS REG DEF FÍS
PLANTILLAS = {'ca-osasuna': """
1,Asier Llamas,POR,D,33,81,81,38000,55000,83 82 80 81 79 77
20,Miguel Planillo,POR,D,22,72,79,18000,22000,75 72 71 73 70 69
2,Alan Rojas,CIE ALA,D,28,79,79,50000,48000,77 76 80 76 82 80
3,David Vatamaniuc,CIE ALA,D,24,78,83,52000,44000,78 75 79 75 80 79
28,Julen Fernández,CIE,D,17,67,78,6000,12000,68 63 67 64 70 68
7,Ion Cerviño,ALA CIE,D,23,79,84,60000,46000,82 77 79 81 76 78
8,Franco Grillo,ALA,I,26,77,79,40000,40000,80 76 76 79 73 76
10,Josu Mendive,ALA PIV,D,25,77,80,42000,40000,79 78 76 78 74 77
14,Shunta Uchida,ALA CIE,I,29,78,78,45000,44000,81 76 79 80 75 77
19,Joaquín Expósito,ALA,I,22,76,82,40000,35000,80 75 75 79 71 74
22,Marc Campàs,ALA PIV,D,25,77,80,42000,38000,79 77 76 78 73 77
25,Javi Larrea,ALA,D,19,69,79,8000,14000,73 67 68 71 66 68
29,Oinatz Zabarte,ALA CIE,I,19,68,78,7000,14000,71 66 68 70 66 67
30,Bruno Petry,PIV,D,37,78,78,20000,48000,70 82 76 77 71 83
47,Aimar Iraurgui,PIV ALA,D,25,75,78,32000,32000,75 77 73 75 70 78
"""}
NACS = {'Alan Rojas':'PY', 'David Vatamaniuc':'HU', 'Franco Grillo':'AR', 'Shunta Uchida':'JP', 'Bruno Petry':'BR'}
def reales(texto):
    out = []
    for fila in texto.strip().splitlines():
        d, n, pos, pie, edad, gr, pot, val, sue, atr = fila.split(',')
        pos = pos.split(); por = pos[0] == 'POR'
        keys = ('REF','COL','MAN','SAL','SAQ','PIE') if por else ('RIT','TIR','PAS','REG','DEF','FÍS')
        out.append({'nombre': n, 'dorsal': int(d), 'posiciones': pos, 'pos': 'GK' if por else {'CIE':'DF','ALA':'MF','PIV':'FW'}[pos[0]],
                    'nac': NACS.get(n, 'ES'), 'nacido': 2026 - int(edad), 'pie': pie, 'gr': int(gr), 'potencial': int(pot),
                    'valor': int(val) / 1e6, 'sueldo': int(sue) / 1000, 'atributos': dict(zip(keys, map(int, atr.split())))})
    return out

usados, clubes = set(), []
for cid, nombre, c1, c2, val, puntos in CLUBES:
    r = random.Random(cid)
    plantel = puestos(r)
    dorsales = [1, 13] + r.sample([n for n in range(2, 31) if n != 13], len(plantel) - 2)
    jug = []
    for (p, linea), dorsal in zip(plantel, dorsales):
        while True:
            n = f'{r.choice(NOMBRES)} {r.choice(APELLIDOS)}'
            if n not in usados: break
        usados.add(n)
        jug.append({'nombre': n, 'dorsal': dorsal, 'posiciones': posiciones(p, r), 'pos': linea, 'nac': 'ES',
                    'nacido': r.randint(1990, 2007), 'pie': r.choice('DDDII'),
                    'gr': max(50, min(90, val + r.randint(-8, 6)))})
    # alas mitad diestros, mitad zurdos; al menos un ala-cierre y un ala-pivot
    alas = [j for j in jug if j['posiciones'][0] == 'ALA']
    for i, j in enumerate(alas): j['pie'] = 'DI'[i % 2]
    for j, otra in zip(r.sample(alas, 2), ['CIE', 'PIV']):
        j['posiciones'] = ['ALA', otra]
    jug = next((reales(t) for k, t in PLANTILLAS.items() if cid.startswith(k)), jug)
    clubes.append({'id': cid, 'nombre': nombre, 'nombre_corto': CORTOS[cid][0], 'corto': CORTOS[cid][1], 'c1': c1, 'c2': c2, 'valoracion': val,
                   'puntos': puntos, 'logo': escudo(cid) or LOGOS.get(cid), 'estadio': PISTAS[cid][0], 'ciudad': PISTAS[cid][1], 'aforo': PISTAS[cid][2], **presupuesto(cid), **equipaciones(cid), 'jugadores': jug})

# palmarés real (clave: títulos)
COMPS = [('league','Primera División'),('cup','Copa de España'),('sc','Supercopa de España'),('kingcup','Copa del Rey'),
         ('ucl','UEFA Futsal Champions League'),('cwc','Recopa de Europa'),('ic','Copa Intercontinental')]
def pal(*n): return {k: v for (k, _), v in zip(COMPS, n) if v}
PALMARES = {'inter': pal(14,11,14,3,5), 'barca': pal(8,7,4,8,4), 'elpozo': pal(5,4,6,2,0,1), 'jimbee': pal(2,0,3),
            'jaen': pal(0,4), 'servigroup': pal(0,1), 'illes': pal(0,0,0,0,3,0,2)}
for c in clubes:
    c['palmares'] = next((v for k, v in PALMARES.items() if c['id'].startswith(k)), {})
# campeones desaparecidos
HIST = [{'nombre': n, 'logo': escudo(i), 'palmares': p} for n, i, p in (
    ('Playas de Castellón FS','hist-playas',pal(2,3,0,0,3)), ('CLM Talavera','hist-talavera',pal(2,1)),
    ('Caja Segovia FS','hist-segovia',pal(1,3,3)), ('Marsanz Torrejón','hist-marsanz',pal(1,2)),
    ('Pinturas Lepanto Zaragoza','hist-lepanto',pal(1,1)), ('Maspalomas Sol de Europa','hist-maspalomas',pal(1,1)))]

db = {'tipo': 'golazo-db', 'paises': [{'nombre': 'España', 'codigo': 'ES', 'historicos': HIST,
      'competiciones': [{'clave': k, 'nombre': n} for k, n in COMPS],
      'divisiones': [{'nombre': 'Primera División', 'clubes': clubes, 'reglas': REGLAS,
      'logo': 'https://cdn.resfu.com/media/img/league_logos/primera-division-futbolsala.png?size=120x&lossy=1'}]}]}
# conserva los avatares hechos en el editor (futsal.json exportado desde el juego)
def jugadores_de(base):
    for p in base['paises']:
        for dv in p['divisiones']:
            for c in dv['clubes']:
                for j in c.get('jugadores', []):
                    yield (c['id'], j['nombre']), j
if (D/'futsal.json').exists():
    previa = json.loads((D/'futsal.json').read_text(encoding='utf-8'))
    avatares = {k: j['avatar'] for k, j in jugadores_de(previa) if j.get('avatar')}
    for k, j in jugadores_de(db):
        if k in avatares: j['avatar'] = avatares[k]
    print(len(avatares), 'avatares conservados')
db['version'] = int(time.time())  # el juego carga sola la de GitHub si es más nueva
(D/'futsal.json').write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(clubes), 'clubes,', sum(1 for c in clubes if c['logo']), 'con escudo')
