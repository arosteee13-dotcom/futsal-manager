#!/usr/bin/env python3
"""Genera datos/futsal.json (formato importable por el juego) con plantillas ficticias.
Escudos: deja imágenes en datos/escudos/<id>.png|jpg|svg|webp y vuelve a ejecutar."""
import base64, json, mimetypes, pathlib, random, re, time, unicodedata, zlib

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
 'melistar': (('#0d3f9f','#f2b21b','#0d3f9f','#0d3f9f','melistar1','#ffffff'), ('#f4f5f1','#163d9e','melistar2','#163d9e','#f4f5f1','#d8a323'), ('#d7ff2b',N)),
 'sala-5': (('#f7f7f4','#d50032','#f7f7f4','#f7f7f4','sala51','#101820'), ('#d50032','#f7f7f4','sala52','#d50032','#d50032','#101820'), ('#d7ff2b','#101820')),
 'ciudad-de-mostoles': (('#0057b8','#ffffff','#0057b8','#0057b8','mostoles1','#101820'), ('#f7f7f7','#101820','mostoles2','#101820','#f7f7f7','#101820'), ('#d7ff2b','#101820')),
 'cd-avanza': (('#0a58c8','#ffffff','#0a58c8','#0a58c8','avanza1','#0b2a5b'), ('#f7f8f7','#0a58c8','avanza2','#0a58c8','#f7f8f7','#0b2a5b'), ('#d7ff2b','#101820')),
 'alzira': (('#0b4fa8','#b6ff2e','#0b4fa8','#0b4fa8','alzira1','#ffffff'), ('#f7f7f5','#101820','alzira2','#f7f7f5','#f7f7f5','#b6ff2e'), ('#d7ff2b','#101820')),
 'entrerrios': (('#0a1f44','#f2c230','#0a1f44','#0a1f44','entrerrios1','#e87722'), ('#f4f1e8','#0a1f44','entrerrios2','#0a1f44','#f4f1e8','#f2c230'), ('#d7ff2b','#101820')),
 'union-africa-ceuti': (('#ffffff','#101820','#ffffff','#ffffff','ceuti1','#d81e2c'), ('#101820','#ffffff','ceuti2','#101820','#101820','#d81e2c'), ('#d7ff2b','#101820')),
 'xerez': (('#1e5bc6','#0a1b3f','#ffffff','#ffffff','xerez1','#ffffff'), ('#f7f8f7','#1e5bc6','xerez2','#ffffff','#ffffff','#0a1b3f'), ('#d7ff2b','#101820')),
 'c-f-s-ribera': (('#f26a21','#ffffff','#101820','#101820','ribera1','#101820'), ('#f5d21f','#101820','ribera2','#f5d21f','#f5d21f','#ffffff'), ('#d7ff2b','#101820')),
 'gasifred': (('#0a5bc4','#ffffff','#0a5bc4','#ffffff','gasifred1','#ffffff'), ('#c8102e','#ffffff','gasifred2','#c8102e','#ffffff','#ffffff'), ('#d7ff2b','#101820')),
 'zambu': (('#f7f7f5','#1b4fa8','#ffffff','#ffffff','zambu1','#39c6c0'), ('#6e1e2e','#f7f7f5','zambu2','#6e1e2e','#6e1e2e','#39c6c0'), ('#d7ff2b','#101820')),
 'burela': (('#f26a21','#101820','#f26a21','#f26a21','burela1','#ffffff'), ('#101820','#f26a21','burela2','#101820','#101820','#ffffff'), ('#d7ff2b','#101820')),
 'mataro': (('#d50032','#0a1f44','#0a1f44','#ffffff','mataro1','#f2c230'), ('#101820','#d50032','mataro2','#101820','#101820','#f2c230'), ('#d7ff2b','#101820')),
 'cd-leganes': (('#ffffff','#d50032','#d50032','#ffffff','leganes1','#0a1f44'), ('#007a33','#ffffff','leganes2','#007a33','#ffffff','#d50032'), ('#d7ff2b','#101820')),
 'montsant': (('#0057b8','#ffffff','#0057b8','#ffffff','montsant1','#d50032'), ('#d50032','#ffffff','montsant2','#d50032','#ffffff','#f2c230'), ('#d7ff2b','#101820')),
 'cefs-prosperitat': (('#ffd200','#101820','#101820','#101820','prosperitat1','#d50032'), ('#0057b8','#101820','prosperitat2','#101820','#101820','#ffd200'), ('#d7ff2b','#101820')),
 'arrels': (('#ffd200','#004c97','#004c97','#004c97','arrels1','#00843d'), ('#004c97','#ffd200','arrels2','#004c97','#004c97','#00843d'), ('#d7ff2b','#101820')),
 'cfs-la-union': (('#5cb3e8','#101820','#101820','#101820','launion1','#ffffff'), ('#ffd200','#101820','launion2','#101820','#101820','#5cb3e8'), ('#d7ff2b','#101820')),
 'frederic': (('#ffffff','#d50032','#101820','#101820','frederic1','#101820'), ('#d50032','#101820','frederic2','#101820','#101820','#ffffff'), ('#d7ff2b','#101820')),
 'accio-sant-marti': (('#f6c500','#121212','#121212','#121212','santmarti1','#ffffff'), ('#ee4d7f','#121212','santmarti2','#121212','#121212','#f6c500'), ('#d7ff2b','#101820')),
 'cerdanyola': (('#0b6b3d','#ffffff','#0b6b3d','#0b6b3d','cerdanyola1','#0b6b3d'), ('#f2571f','#121212','cerdanyola2','#121212','#121212','#ffffff'), ('#d7ff2b','#101820')),
 'sizen-badalona': (('#c9d84a','#121212','#14213d','#1d4ed8','badalona1','#2f5f38'), ('#7a1f3d','#121212','badalona2','#121212','#1d4ed8','#cd2f6a'), ('#d7ff2b','#101820')),
 'boscosants': (('#ffffff','#1d4fa0','#ffffff','#ffffff','boscosants1','#1d4fa0'), ('#741e28','#121212','boscosants2','#121212','#121212','#a3223f'), ('#d7ff2b','#101820')),
 'ae-les-corts': (('#0f7a3d','#ffffff','#121212','#0f7a3d','lescorts1','#f2d21f'), ('#c4c4c4','#121212','lescorts2','#121212','#ffffff','#5c5c5c'), ('#d7ff2b','#101820')),
 'thotsala': (('#101010','#101010','#101010','#101010','thotsala1','#ffffff'), ('#d81f26','#121212','thotsala2','#121212','#121212','#d81f26'), ('#d7ff2b','#101820')),
 'gracia-futbol-sala': (('#f26a1b','#121212','#121212','#121212','gracia1','#1b1b1b'), ('#ffffff','#1c3f7a','gracia2','#121212','#1d4ed8','#1c3f7a'), ('#d7ff2b','#101820')),
}
def equipaciones(cid):
    k, (a, b, g) = next((k, v) for k, v in EQUIPACIONES.items() if cid.startswith(k))
    e = {'primera': {'s': a[0], 't': a[1], 'sh': a[2], 'so': a[3], 'pat': a[4]},
         'segunda': {'s': b[0], 't': b[1], 'sh': b[3] if len(b) > 3 else b[0], 'so': b[4] if len(b) > 4 else b[0], 'pat': b[2] if len(b) > 2 else 'plain'},
         'portero': list(g)}
    if len(a) > 5:
        e['primera']['d'] = a[5]
    if len(b) > 5:
        e['segunda']['d'] = b[5]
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
# nacionalidad opcional como último campo (si falta, se toma de NACS o 'ES')
PLANTILLAS = {'barca': """
21,Dídac Plana,POR,D,36,88,88,85000,150000,91 90 87 89 84 82,ES
26,Miquel Feixas,POR,D,29,84,84,110000,105000,88 85 83 86 78 75,ES
6,Antonio Pérez,CIE ALA,D,26,88,90,210000,145000,87 80 90 81 91 89,ES
17,João Victor,CIE ALA,D,26,86,88,165000,130000,84 79 86 78 89 88,BR
22,Souheil Mouhoudine,CIE ALA,D,31,86,86,115000,135000,85 78 89 82 87 84,FR
3,Matheus Rodrigues,ALA CIE,I,30,87,87,130000,140000,86 88 88 89 78 86,BR
8,Adolfo Fernández,ALA PIV,D,33,89,89,120000,175000,91 89 87 89 85 91,ES
11,Mamadou Touré,ALA CIE,I,25,85,88,150000,115000,92 77 83 88 76 84,FR
13,Catela,ALA,I,31,89,89,160000,175000,90 91 90 94 68 83,ES
14,Eric Martel,ALA CIE,I,34,84,84,65000,110000,82 85 86 84 77 82,ES
16,Sergio González,ALA,D,29,85,85,125000,120000,88 85 85 87 72 83,ES
23,Luciano Gauna,ALA,I,25,84,87,135000,110000,88 82 84 87 71 82,AR
7,Higor de Souza,PIV,D,28,86,87,160000,135000,80 89 81 85 62 92,BR
10,Pito,PIV ALA,D,35,92,92,180000,230000,89 94 90 96 66 94,BR
""", 'illes': """
1,Carlos Barrón,POR,D,39,83,83,25000,70000,85 87 84 81 80 76,ES
2,Dennis Cavalcanti,POR,D,28,86,87,145000,115000,89 86 85 88 84 82,BR
3,Luan Muller,POR,D,33,86,86,95000,120000,87 85 84 86 88 91,AM
20,Deivão,CIE ALA,D,25,82,86,95000,75000,83 77 82 78 84 84,BR
23,Manuel Piqueras,CIE,D,30,82,82,65000,75000,79 78 82 74 85 85,ES
44,Lucas Machado,CIE,D,29,84,84,105000,90000,81 82 84 76 87 86,BR
7,David Peña,ALA CIE,D,26,83,85,100000,80000,86 79 84 85 78 82,ES
11,Júlio Zanotto,ALA CIE,I,30,83,83,75000,80000,83 80 85 82 81 83,BR
12,Lucão,ALA PIV,I,30,87,87,135000,135000,89 87 86 92 67 84,BR
14,Carlos Gómez,ALA,D,25,80,84,70000,60000,84 77 80 83 71 79,ES
17,Diego Nunes,ALA,D,32,85,85,80000,110000,88 84 85 89 72 81,BR
27,Ernesto Gris,ALA PIV,I,26,84,86,115000,90000,87 85 83 87 71 83,BR
9,Charuto,PIV,D,33,85,85,75000,110000,77 88 80 82 60 91,BR
10,Fabinho,PIV ALA,I,25,88,91,220000,145000,90 90 85 91 65 87,BR
13,Rodrigo Monteiro,PIV ALA,D,24,81,85,85000,65000,81 82 78 82 63 83,BR
99,Alisson Neves,PIV,D,27,82,84,85000,75000,76 84 77 79 61 88,BR
""", 'catgas': """
1,Pau López,POR,D,21,77,84,55000,42000,80 77 76 78 74 73,ES
25,Marcos Ferreyra,POR,D,25,80,84,75000,55000,83 81 79 81 77 75,AR
3,Marc Tolrà,CIE ALA,D,35,81,81,30000,65000,74 79 85 75 83 81,ES
17,Sebas Corso,CIE ALA,D,34,82,82,40000,70000,79 77 83 75 85 84,AR
18,Nil Tent 'Niel·lo',CIE ALA,D,21,76,83,48000,38000,78 71 77 72 79 77,ES
4,Uri Santos,ALA,I,29,79,79,50000,50000,82 78 79 81 72 77,ES
7,Víctor Ramos,ALA CIE,D,25,79,82,60000,48000,81 76 80 80 76 79,ES
10,Pol Pacheco,ALA PIV,I,32,83,83,60000,80000,84 86 84 86 67 80,ES
11,Víctor Pérez,ALA,D,25,78,81,50000,45000,81 76 78 80 69 76,ES
12,Aniol Vendrell,ALA,D,20,73,81,28000,26000,77 71 73 75 65 71,ES
28,Luis Medina,ALA,D,20,72,80,24000,24000,76 70 72 74 64 70,ES
33,Dylan Vargas,ALA,I,26,78,80,48000,46000,82 77 77 81 68 75,CO
8,Lucas Granda,PIV,D,23,78,83,55000,46000,75 80 75 78 58 82,AR
23,Eric Pérez,PIV ALA,D,25,78,81,52000,48000,77 79 76 78 62 80,ES
""", 'jimbee': """
1,Chemi,POR,D,30,87,87,125000,135000,90 88 85 88 84 81,ES
21,David Allan,POR,D,23,77,84,50000,42000,80 77 76 78 74 73,BR
22,Chispi,POR,D,28,81,82,70000,65000,84 81 80 82 77 75,ES
3,Juninho,CIE ALA,D,27,84,85,115000,95000,84 81 84 79 85 85,BR
5,Agustín Plaza,CIE ALA,D,24,81,85,85000,68000,81 76 81 76 83 83,AR
8,Tomaz Braga,CIE,D,36,85,85,65000,115000,79 83 86 76 88 87,ES
23,Darío Gil,CIE ALA,D,29,84,84,105000,90000,83 80 84 78 86 85,ES
6,Carlos Alonso,ALA,D,20,72,81,25000,24000,76 70 72 74 64 70,ES
7,Gon Castejón,ALA CIE,D,27,83,84,95000,80000,85 81 83 84 79 83,ES
10,Cortés,ALA,I,29,85,85,120000,105000,88 84 85 88 72 82,ES
12,Renato,ALA PIV,I,28,85,86,130000,105000,87 86 84 87 73 84,ES
13,Mellado,ALA CIE,D,27,89,90,230000,165000,90 88 90 91 85 90,ES
14,Gabriel Motta,ALA PIV,I,27,87,88,175000,140000,88 91 87 90 69 84,IT
77,Adri Rubio,ALA,D,20,73,81,28000,26000,76 70 72 74 64 70,ES
9,Pablo Ramírez,PIV ALA,I,25,87,89,185000,135000,86 89 84 88 65 89,ES
11,Waltinho,PIV,D,35,85,85,65000,115000,77 88 80 83 60 90,BR
17,Dani Ruano,PIV,D,19,71,81,22000,22000,72 73 69 71 56 75,ES
20,Muhammad Osamanmusa,PIV,D,28,85,86,135000,105000,84 87 79 84 62 89,TH
""", 'elpozo': """
1,Antonio Navarro,POR,D,25,83,87,115000,80000,86 83 82 84 79 77,ES
19,Edu Sousa,POR,D,30,88,88,145000,145000,91 89 87 89 83 80,PT
38,Juanjo,POR,D,21,73,82,30000,26000,76 73 72 74 70 69,ES
8,Ricardo Mayor,CIE ALA,D,26,85,87,145000,110000,84 80 85 78 88 87,ES
15,Ander Barranco,CIE,D,20,72,81,25000,24000,73 67 72 68 75 74,ES
51,Bebe,CIE,D,36,83,83,40000,90000,74 83 85 74 85 85,ES
4,Guille Tomás,ALA,D,20,72,80,24000,24000,76 70 72 74 64 70,ES
9,Adrián Rivera,ALA CIE,D,24,84,87,130000,95000,87 81 84 85 79 84,ES
10,Ricardinho,ALA,I,26,85,87,145000,115000,89 84 85 90 68 81,BR
11,Marcel,ALA PIV,I,30,90,90,200000,190000,92 91 89 93 72 88,BR
14,Pachu,ALA CIE,D,23,81,85,85000,68000,83 78 81 82 76 81,ES
16,David Álvarez,ALA PIV,I,28,85,86,135000,110000,87 86 84 87 71 83,ES
31,Gadeia,ALA CIE,D,38,86,86,55000,130000,81 90 89 87 81 84,BR
33,Ligeiro,ALA,D,23,79,84,70000,55000,84 77 78 83 67 76,BR
49,Andrés Meseguer,ALA,I,20,74,82,32000,28000,78 72 74 76 66 72,ES
70,Mario Sánchez,ALA,D,19,70,80,20000,20000,74 68 70 72 63 69,ES
7,Dener,PIV,D,31,86,86,115000,125000,78 89 81 84 61 91,BR
17,Gonzalo Santa Cruz,PIV ALA,D,23,81,85,85000,68000,79 83 78 81 61 84,ES
18,Tomáš Drahovský,PIV ALA,D,34,85,85,75000,110000,80 88 82 84 63 88,SK
""", 'inter': """
1,Jesús Herrero,POR,D,40,87,87,40000,140000,90 89 87 88 81 78,ES
15,Raúl Jiménez,POR,D,21,73,82,30000,26000,76 73 72 74 70 69,ES
27,Jesús García,POR,D,25,84,87,125000,90000,87 84 83 85 80 79,ES
28,Óscar Delgado,POR,D,19,70,80,20000,20000,73 70 69 71 67 66,ES
29,Andrés García,POR,D,19,69,79,18000,18000,72 69 68 70 66 65,ES
4,Tony Escribano,CIE ALA,D,27,83,85,105000,80000,82 77 83 77 86 85,ES
8,Raya,CIE ALA,D,29,87,87,155000,135000,84 83 88 79 90 89,ES
2,Cecilio,ALA PIV,D,34,87,87,85000,140000,89 86 86 88 77 89,ES
5,Chaguinha,ALA CIE,D,38,83,83,35000,95000,81 78 83 81 84 85,GE
6,Raúl Gómez,ALA PIV,D,31,87,87,120000,135000,88 88 86 88 75 86,ES
7,Harrison Santos,ALA,D,25,83,86,110000,80000,87 80 82 85 72 81,CO
10,Javier Mínguez,ALA CIE,D,30,87,87,135000,135000,90 85 87 89 80 86,ES
11,Paniagua,ALA,I,28,87,88,175000,140000,88 90 87 90 70 83,ES
12,Jó Mahrez,ALA PIV,I,28,81,83,75000,65000,85 79 80 83 68 80,AO
14,Mario Rivillos,ALA PIV,I,36,86,86,65000,130000,81 89 90 89 73 81,ES
31,Ángel Anchuelo,ALA,D,22,75,83,38000,30000,79 73 75 77 67 73,ES
32,Gabriel Marín,ALA,D,20,72,81,25000,24000,76 70 72 74 64 70,ES
99,Marvin Ghislandi,ALA CIE,D,27,82,84,90000,75000,83 82 81 82 74 85,BE
17,Pirata,PIV ALA,D,26,83,85,105000,85000,80 85 80 82 64 86,ES
39,Jesús Gordillo,PIV,D,25,87,90,195000,135000,82 89 83 86 63 91,ES
""", 'jaen': """
1,Espindola,POR,D,33,85,85,75000,105000,87 85 83 86 86 88,BR
12,Frezzatto,POR,D,26,79,83,65000,50000,82 79 78 80 76 74,BR
13,Hugo Montoro,POR,D,20,72,81,25000,24000,75 72 71 73 69 68,ES
3,Power Raggiati,CIE ALA,D,26,82,84,95000,75000,83 77 82 78 84 84,AR
5,João Salla,CIE ALA,D,29,83,83,90000,80000,82 83 83 77 85 85,BR
8,Boyis,CIE,D,36,84,84,45000,95000,76 81 85 74 88 87,ES
6,Dani Zurdo,ALA,I,26,86,88,160000,120000,89 85 86 90 72 82,ES
7,Nando,ALA CIE,I,29,82,82,75000,70000,83 81 82 82 76 81,BR
10,Eloy Rojas,ALA PIV,D,31,84,84,80000,95000,83 86 85 85 73 82,ES
15,Lemine,ALA,I,23,79,84,70000,52000,83 77 78 82 68 76,ES
17,Bynho,ALA,D,33,83,83,50000,85000,85 82 83 86 70 80,BR
21,Míchel,ALA CIE,D,33,83,83,50000,85000,82 81 85 83 80 84,ES
29,César Velasco,ALA PIV,I,29,84,84,100000,90000,87 84 83 86 71 82,ES
4,Esteban Cejudo,PIV,D,31,83,83,75000,85000,77 85 78 80 60 88,ES
14,Alan Brandi,PIV ALA,D,39,86,86,45000,120000,79 88 85 86 65 89,AR
41,Mati Rosa,PIV,D,31,86,86,115000,125000,81 89 81 84 62 91,AR
""", 'vina': """
1,Borja Puerta,POR,D,26,83,86,110000,78000,87 84 82 84 78 75,ES
25,Pato,POR,D,22,80,85,85000,55000,83 80 79 81 78 76,BR
28,Pablo Castellanos,POR,D,20,71,80,22000,20000,74 71 70 72 68 67,ES
6,Alberto García,CIE ALA,D,28,79,80,55000,50000,78 75 79 74 81 81,ES
8,João Silveira,CIE,D,25,82,85,95000,75000,81 80 82 75 85 84,BR
17,Adrián Tapias,CIE ALA,D,23,77,83,55000,45000,78 72 77 73 79 78,ES
2,José Mario,ALA CIE,D,27,80,81,65000,58000,82 77 80 81 76 79,ES
10,Alex Fonseca,ALA,I,26,81,83,80000,65000,84 81 81 84 68 78,BR
11,Rodrigo Álvarez,ALA,D,23,77,83,55000,45000,80 75 77 79 68 75,AR
16,Álex Naranjo,ALA PIV,I,25,80,83,75000,60000,83 80 79 82 69 78,ES
19,Lautaro Yáñez,ALA,I,23,78,84,65000,48000,82 76 78 81 67 75,AR
20,Carlos Bartolomé,ALA CIE,D,27,81,82,75000,65000,83 79 82 82 75 80,ES
21,Pablo Otero,ALA,D,22,76,83,48000,40000,79 74 76 78 67 74,ES
61,Mateus Torres,ALA PIV,I,25,82,85,95000,75000,85 83 81 85 69 80,BR
7,Jorge Carrasco,PIV,D,23,82,86,100000,72000,79 84 78 81 60 86,ES
9,Nicolás Marrón,PIV ALA,D,23,78,83,60000,48000,76 80 75 78 59 81,ES
77,Juanan Moraleja,PIV,D,32,79,79,40000,55000,73 81 76 76 58 84,ES
""", 'o-parrulo': """
1,Canoli,POR,D,21,72,81,25000,22000,75 72 71 73 69 68,ES
28,Caio César,POR,D,27,80,83,75000,55000,83 80 79 81 77 75,BR
97,Alejandro Palazón,POR,D,23,77,83,50000,38000,80 77 76 78 74 72,ES
3,Jorge Quelle,CIE ALA,D,23,76,82,45000,36000,77 72 76 73 78 77,ES
5,Lucas Farias,CIE ALA,D,24,80,85,85000,52000,81 77 81 76 82 82,BR
19,Borja Salgueiro,CIE,D,20,70,80,18000,18000,71 65 70 66 73 72,ES
19,Rubén Orzáez,CIE ALA,D,33,79,79,32000,52000,76 78 80 75 81 80,ES
4,Lucas Rodríguez,ALA,D,18,71,82,25000,20000,75 69 71 73 63 69,ES
6,David Novoa,ALA CIE,D,24,81,85,90000,58000,85 80 81 84 73 79,ES
7,Rikelme,ALA,I,25,77,82,52000,42000,81 75 76 80 67 75,BR
9,Yan Matheus,ALA PIV,I,31,79,79,42000,52000,81 80 78 81 67 78,BR
11,Diogo Schlemper,ALA,D,31,78,78,38000,48000,80 77 78 80 69 77,BR
12,Jhoy,ALA CIE,I,26,78,81,55000,46000,81 76 78 80 73 77,BR
14,Rubi,ALA,D,21,72,80,22000,22000,76 70 72 74 64 70,ES
4,Iker Picos,PIV,D,18,69,80,18000,18000,70 71 67 69 55 73,ES
14,Turbi,PIV ALA,D,23,75,81,40000,34000,74 77 73 75 58 78,ES
23,Brayan,PIV,D,23,78,84,65000,46000,77 80 75 78 58 82,BR
96,Malaguti,PIV ALA,D,30,79,79,45000,52000,75 81 77 78 59 83,ES
""", 'quesos': """
16,Mario Cerezo,POR,D,21,72,81,25000,22000,75 72 71 73 69 68,ES
18,Javi Bule,POR,D,26,79,82,65000,48000,82 79 78 80 76 74,ES
25,Schütt,POR,D,27,80,82,75000,55000,83 80 79 81 77 75,BR
3,Unai Izquierdo,CIE ALA,D,22,75,82,42000,34000,76 71 75 72 77 76,ES
5,Ribeirão,CIE ALA,D,28,80,81,70000,55000,79 77 80 74 83 82,BR
21,Pablo Moreno,CIE,D,22,74,81,35000,30000,75 70 74 71 76 75,ES
2,Bernat Povill,ALA CIE,D,25,82,85,100000,68000,85 81 82 84 75 81,ES
7,Javi Alonso,ALA PIV,I,33,82,82,45000,70000,81 84 83 84 71 79,ES
8,Pablo Robles,ALA,I,24,78,83,60000,46000,81 77 78 80 69 76,ES
10,Antoñito,ALA,D,36,80,80,30000,58000,77 81 82 83 68 77,ES
11,Álvaro López,ALA CIE,D,28,79,80,60000,52000,80 77 80 80 75 79,ES
20,Aarón Canales,ALA,D,20,71,80,22000,20000,75 69 71 73 63 69,ES
22,Khalid Bouzid,ALA PIV,I,28,81,82,80000,62000,84 80 80 84 70 79,MA
23,Humberto,ALA PIV,D,38,81,81,30000,65000,76 83 81 82 67 83,BR
70,Eloy de Pablos,ALA CIE,D,24,78,83,60000,46000,80 76 78 79 73 77,ES
9,Daniel Gabriel,PIV,D,32,83,83,65000,78000,78 86 79 82 60 87,ES
13,Yann Barbosa,PIV,D,22,75,82,42000,34000,74 77 72 75 57 79,BR
14,Leandrinho,PIV ALA,I,27,80,82,75000,58000,78 82 77 80 59 83,BR
77,Carlos Valladares,PIV,D,21,72,81,25000,22000,71 74 69 72 56 76,ES
""", 'servigroup': """
12,Gio González,POR,D,31,80,80,50000,55000,83 81 79 81 77 75,PY
28,Alejandro Cervera,POR,D,21,73,82,28000,24000,76 73 72 74 70 69,ES
2,Carlos Sanz,CIE ALA,D,30,80,80,55000,58000,79 77 80 74 83 82,VE
16,Bernardo Araya,CIE ALA,D,33,80,80,40000,58000,77 78 81 75 82 82,CL
10,Pablo Muñoz,ALA PIV,I,26,81,84,85000,62000,84 81 80 84 69 79,ES
11,Carles Saladié,ALA,I,25,79,82,65000,48000,82 77 79 81 69 77,ES
14,Víctor Pérez,ALA CIE,D,25,78,81,55000,45000,80 76 78 79 74 78,ES
17,Bruno Barea,ALA,D,20,72,81,25000,22000,76 70 72 74 64 70,ES
18,Elías Beltrán,ALA CIE,D,33,81,81,45000,65000,79 80 83 82 76 80,ES
23,Diego Quintela,ALA PIV,D,35,82,82,40000,72000,78 85 83 84 68 82,ES
32,Puchy,ALA,I,23,77,83,55000,42000,81 75 77 80 68 75,ES
7,Pablo García,PIV,D,20,71,80,22000,20000,72 73 69 71 56 75,ES
9,Yunii,PIV,D,26,80,83,75000,58000,76 82 76 79 58 85,MA
20,Diego Sancho,PIV ALA,D,27,81,83,85000,62000,78 83 78 81 60 85,ES
""", 'cordoba': """
1,Víctor Areales,POR,D,26,80,83,75000,55000,83 80 79 81 78 77,ES
12,Fabio Alvira,POR,D,36,81,81,30000,65000,84 83 81 81 77 74,ES
25,Álvaro Aguayo,POR,D,20,71,80,22000,20000,74 71 70 72 68 67,ES
2,Hugo Expósito,CIE ALA,D,23,77,83,52000,42000,78 73 77 73 79 78,ES
23,Murilo Duarte,CIE ALA,D,28,80,81,70000,58000,79 77 80 74 83 82,BR
5,Faly,ALA,D,20,72,81,25000,22000,76 70 72 74 64 70,ES
6,Pablo Ordóñez,ALA PIV,I,24,81,86,95000,62000,85 81 80 84 68 79,ES
7,Zequi,ALA,I,33,81,81,40000,62000,80 82 82 83 70 79,ES
8,David Fernández,ALA,D,20,71,80,22000,20000,75 69 71 73 63 69,ES
10,Lucas Perin,ALA CIE,I,29,82,82,85000,68000,84 83 82 85 71 80,BR
11,Ivi,ALA,D,25,80,83,75000,55000,83 80 79 82 69 78,ES
14,Javier Aranda,ALA CIE,D,25,77,81,50000,42000,79 75 77 78 73 77,ES
18,Alberto Peinado,ALA,D,21,73,81,28000,24000,77 71 73 75 65 71,ES
21,Diego Tosina,ALA CIE,D,22,75,82,42000,32000,78 73 75 76 71 75,ES
22,Titi del Rey,ALA,I,23,77,83,55000,42000,81 75 77 80 67 75,AR
77,Alvarito,ALA,D,21,74,82,35000,28000,78 72 74 76 66 72,ES
9,Miguel Palacio,PIV,D,25,80,83,75000,55000,76 82 76 79 58 85,ES
20,Pablo Ibarra,PIV ALA,D,24,78,82,60000,46000,77 80 76 78 60 82,UY
""", 'sur-seeds': """
12,Vandeson,POR,D,25,80,84,75000,48000,83 80 79 81 78 76,BR
15,Jesús Gómez,POR,D,24,76,82,45000,34000,79 76 75 77 73 71,ES
3,Josete,CIE ALA,D,29,77,78,45000,38000,77 74 77 73 79 78,ES
4,Dela,CIE,D,26,77,80,50000,38000,76 73 77 72 79 79,ES
2,Andrés Geraghty,ALA PIV,I,28,82,83,95000,62000,85 83 82 86 69 80,AR
7,Arnaldo Báez,ALA PIV,D,30,81,81,75000,58000,82 82 81 83 72 83,PY
11,Nacho Gil,ALA,D,23,75,82,42000,32000,79 73 75 77 66 73,ES
14,Juanico,ALA,I,24,79,84,70000,46000,83 79 78 82 68 76,ES
17,Pope,ALA CIE,D,25,79,83,65000,46000,81 77 79 80 74 79,AR
20,Nico Rosa,ALA PIV,D,24,79,83,68000,46000,82 79 78 81 69 78,AR
21,Beto,ALA,I,28,80,81,70000,52000,84 80 79 83 68 77,BR
29,Isma Vacas,ALA,D,23,75,82,40000,32000,78 73 75 77 67 74,ES
9,Cristian Rubio,PIV ALA,D,25,81,85,90000,55000,79 84 78 81 60 85,ES
10,Santiago Rufino,PIV ALA,D,24,80,84,80000,50000,78 82 77 80 59 84,AR
19,Cola,PIV,D,26,76,79,42000,36000,72 78 73 75 57 81,ES
28,Cristian Povea,PIV ALA,D,23,76,82,45000,36000,75 78 74 77 58 79,ES
""", 'noia': """
19,Di Fanti,POR,D,37,81,81,30000,62000,84 83 81 81 78 75,BR
21,Peixe,POR,D,29,80,81,70000,55000,83 80 79 81 77 75,BR
26,Raúl Mosquera,POR,D,19,70,80,20000,18000,73 70 69 71 67 66,ES
27,Cristian Giraldo,POR,D,20,71,80,22000,20000,74 71 70 72 68 67,ES
5,David Montero,CIE ALA,D,24,78,83,60000,46000,79 74 78 74 80 79,ES
6,Mykola Mykytiuk,CIE ALA,D,30,82,82,85000,68000,80 81 82 76 84 85,UA
14,Juampi Cuello,CIE ALA,D,30,81,81,75000,62000,79 78 81 75 84 83,AR
7,Leandro Altamirano,ALA PIV,I,27,81,83,85000,62000,84 81 80 84 69 79,AR
10,Tiago Macedo,ALA,D,22,78,85,68000,48000,82 76 78 81 67 75,PT
11,Charly,ALA PIV,D,24,78,83,60000,46000,81 77 78 80 69 76,ES
13,Koeman,ALA,D,18,71,82,25000,20000,75 69 71 73 63 69,ES
15,Marco Cepeda,ALA,D,20,71,80,22000,20000,75 69 71 73 63 69,ES
20,David Pazos,ALA CIE,I,33,82,82,45000,70000,79 84 85 83 76 80,ES
23,Thierry,ALA,I,22,77,84,60000,42000,81 75 77 80 67 75,BR
25,Oliver Chenel,ALA,D,20,71,80,22000,20000,75 69 71 73 63 69,ES
77,Rubi Lemos,ALA,D,39,78,78,20000,50000,74 80 81 80 71 76,ES
9,Leozin,PIV,D,24,79,84,70000,50000,78 81 76 80 58 83,BR
16,Biel,PIV ALA,I,30,80,80,60000,58000,77 82 77 80 59 84,BR
22,Dani Colón,PIV,D,23,77,83,55000,42000,75 79 74 78 58 81,ES
24,Ismael López,PIV ALA,D,27,79,81,65000,52000,76 81 76 79 59 83,ES
""", 'wanapix': """
1,Sergio Hernando,POR,D,21,71,80,22000,20000,74 71 70 72 68 67,ES
2,Jackson Sant'Anna,POR,D,29,79,80,65000,50000,82 79 78 80 77 76,BR
25,Héctor Campo,POR,D,19,70,80,20000,18000,73 70 69 71 67 66,ES
25,Benjamín Aibar,POR,D,19,69,79,18000,18000,72 69 68 70 66 65,ES
25,Iván Bernad,POR,D,32,80,80,45000,55000,83 81 79 81 77 75,ES
4,Óscar Villanueva,CIE ALA,D,27,78,80,55000,45000,78 74 78 74 80 79,ES
7,Xuxu,CIE ALA,D,28,79,80,65000,50000,78 76 79 74 81 81,BR
9,Quique Hernando,CIE,D,21,72,81,25000,22000,73 67 72 68 75 74,ES
24,Adri Ortego,CIE ALA,D,33,81,81,40000,62000,77 80 83 77 83 82,ES
3,Leo Rondón,ALA,D,19,70,80,20000,18000,74 68 70 72 63 69,ES
3,Iván Alegre,ALA,D,24,76,81,45000,36000,79 74 76 78 67 74,AR
5,Juan Bautista Brasesco,ALA CIE,D,26,79,82,68000,48000,81 77 79 80 75 79,AR
9,Joserru,ALA,D,21,72,81,25000,22000,76 70 72 74 64 70,ES
10,Raúl López,ALA PIV,I,26,79,82,68000,48000,82 79 78 81 69 77,ES
11,Mikel Pérez,ALA,D,20,72,81,25000,22000,76 70 72 74 64 70,ES
11,Miguel Lahoz,ALA CIE,D,22,74,82,35000,28000,77 72 74 75 70 74,ES
15,Santino Oilhaborda,ALA,I,21,76,84,50000,36000,80 74 76 79 66 73,AR
16,Kike Liao,ALA,D,22,74,82,35000,28000,78 72 74 76 66 72,ES
28,Célio Coque,ALA,I,26,80,83,75000,55000,84 80 79 83 68 78,PT
8,Richi Felipe,PIV CIE,D,35,79,79,30000,52000,73 81 78 77 64 83,ES
18,Augusto Van De Casteele,PIV ALA,D,26,78,81,60000,46000,76 80 75 78 59 82,AR
33,Samu Freire,PIV,D,24,78,83,65000,46000,76 80 75 78 58 82,BR
""", 'ca-osasuna': """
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
PLANTILLAS['sant-quirze'] = """
1,Martí Puig,POR,D,25,58,60,9000,14000,58 56 55 57 52 50
13,Sergi Muñoz,POR,D,24,60,63,12000,16000,60 58 57 59 54 55
4,Ferran Ruiz,ALA PIV,D,27,60,62,15000,18000,62 58 56 61 50 60
5,Albert Reina Ferrando,CIE,D,30,61,61,14000,19000,55 52 60 54 63 62
6,Pol Sisteró,CIE,D,26,58,61,11000,16000,58 50 57 55 60 58
7,Àlex Andrés Castilla,ALA,D,25,60,63,15000,18000,63 56 58 64 48 55
9,Marc Sánchez,ALA,I,23,58,63,12000,15000,64 55 55 62 47 54
10,Arnau García Ciuró,PIV,D,29,62,62,14000,20000,55 63 58 60 45 66
11,Octavi Ribé,PIV,D,24,59,63,13000,17000,56 60 55 58 44 62
14,Aitor Molina,ALA,I,22,56,61,9000,12000,62 54 54 60 46 53
15,Iker Codina,ALA,I,21,55,61,8000,11000,61 53 55 59 45 52
21,Marc Garcia,ALA,D,28,59,60,11000,16000,60 57 57 61 49 57
77,Guillem Armengol,ALA PIV,D,26,58,61,12000,16000,57 58 56 59 48 61
"""

PLANTILLAS['catgas-b'] = """
1,Abraham,POR,D,20,58,68,12000,14000,58 60 56 61 53 55
15,Oriol Blasco,POR,D,19,57,70,11000,13000,59 56 55 57 53 52
23,Gerard Álvarez,POR,I,18,55,69,9000,10000,55 55 52 58 53 50
4,Pol,CIE,D,20,59,71,13000,15000,58 53 58 57 64 62
5,Marc López,CIE,D,21,60,69,13000,15000,58 54 61 55 63 65
6,Biel Buscà,CIE,I,19,58,72,12000,14000,54 49 59 53 64 60
8,Lluís Oliver,ALA,D,20,60,73,14000,16000,62 56 60 64 48 57
10,Neil Hernández,ALA,I,20,61,74,15000,17000,67 57 63 63 53 60
11,Julen Cepeda,ALA,D,19,58,71,12000,14000,60 54 56 64 48 57
7,Marcos,ALA,D,18,56,70,10000,12000,58 54 56 60 47 53
14,Víctor Sánchez,ALA,D,20,59,70,13000,15000,62 55 61 64 47 54
18,Naim Ràfols,ALA,I,19,58,72,12000,14000,63 56 57 64 47 54
17,Gaizka,ALA,D,18,56,71,10000,12000,61 55 56 60 47 51
12,Roger Grau,ALA,D,18,56,70,10000,12000,62 52 58 58 44 55
9,Aleix Molist,PIV,D,20,60,73,14000,16000,54 64 59 59 49 68
16,Manuel Atienza,PIV,D,18,56,70,10000,12000,53 57 57 58 43 63
19,Ángel David Hernández,PIV,I,18,57,71,11000,13000,52 59 58 58 44 65
"""

PLANTILLAS['accio-sant-marti'] = """
1,Óscar Pararols Bueno,POR,D,27,53,53,5000,6000,55 53 54 56 48 50
21,David Blanco Delgado,POR,D,22,49,56,2000,2000,50 47 48 50 44 44
3,Gerard Soto Sánchez,CIE,D,25,50,52,2000,2000,46 40 52 45 52 51
5,Xavier Vidal i Ferreres,CIE,D,26,52,52,4000,5000,50 42 52 50 57 55
10,Adrià de Castro Gotor,ALA,I,24,53,56,5000,6000,56 50 51 57 43 52
11,Ricard Daviu,ALA,D,25,50,52,2000,2000,56 47 51 52 41 46
14,Joan Cots Vintró,ALA,D,23,50,55,3000,3000,53 48 48 53 41 49
17,Aleix Gutiérrez Garijo,ALA,D,23,52,57,5000,6000,56 48 54 54 43 48
18,Adrián,ALA,D,21,50,58,3000,3000,55 48 48 54 42 47
23,Eloi Borregón Llambí,PIV,D,24,52,55,4000,5000,50 57 49 52 38 59
92,Andrés López Ruiz,PIV,I,25,51,53,3000,3000,45 54 51 49 39 58
"""

# avatares del Sant Quirze Vallès FS (según las fotos del club)
AVATARES = {
 'Martí Puig': {'piel':'#e6b183','pelo':'corto','colorPelo':'#3a2418','barba':'barba','colorBarba':'#3a2418','colorOjos':'#3a2a1a'},
 'Sergi Muñoz': {'piel':'#e6b183','pelo':'degradado','colorPelo':'#b9b6ae','barba':'barba','colorBarba':'#b9b6ae','colorOjos':'#5a3d1e'},
 'Ferran Ruiz': {'piel':'#d29a68','pelo':'corto','colorPelo':'#1a120d','barba':'ninguna','colorBarba':None,'colorOjos':'#3a2a1a'},
 'Albert Reina Ferrando': {'piel':'#d29a68','pelo':'corto','colorPelo':'#1a120d','barba':'barba','colorBarba':'#1a120d','colorOjos':'#3a2a1a'},
 'Pol Sisteró': {'piel':'#e6b183','pelo':'rizoscortos','colorPelo':'#55341f','barba':'perilla','colorBarba':'#55341f','colorOjos':'#5a3d1e'},
 'Àlex Andrés Castilla': {'piel':'#e6b183','pelo':'rizado','colorPelo':'#55341f','barba':'perillabigote','colorBarba':'#3a2418','colorOjos':'#3a6b5a'},
 'Marc Sánchez': {'piel':'#d29a68','pelo':'rizoscortos','colorPelo':'#3a2418','barba':'barba','colorBarba':'#3a2418','colorOjos':'#3a2a1a'},
 'Arnau García Ciuró': {'piel':'#e6b183','pelo':'ondulado','colorPelo':'#55341f','barba':'perilla','colorBarba':'#55341f','colorOjos':'#3a2a1a'},
 'Octavi Ribé': {'piel':'#d29a68','pelo':'corto','colorPelo':'#1a120d','barba':'barba','colorBarba':'#1a120d','colorOjos':'#3a2a1a'},
 'Aitor Molina': {'piel':'#d29a68','pelo':'degradado','colorPelo':'#1a120d','barba':'perilla','colorBarba':'#1a120d','colorOjos':'#3a2a1a'},
 'Iker Codina': {'piel':'#e6b183','pelo':'lado','colorPelo':'#1a120d','barba':'bigote','colorBarba':'#1a120d','colorOjos':'#3a2a1a'},
 'Marc Garcia': {'piel':'#e6b183','pelo':'arriba','colorPelo':'#55341f','barba':'barba','colorBarba':'#55341f','colorOjos':'#5a3d1e'},
 'Guillem Armengol': {'piel':'#d29a68','pelo':'corto','colorPelo':'#3a2418','barba':'barba','colorBarba':'#3a2418','colorOjos':'#3a2a1a'},
}

NACS = {'Alan Rojas':'PY', 'David Vatamaniuc':'HU', 'Franco Grillo':'AR', 'Shunta Uchida':'JP', 'Bruno Petry':'BR'}
def reales(texto):
    out = []
    for fila in texto.strip().splitlines():
        campos = fila.split(',')
        d, n, pos, pie, edad, gr, pot, val, sue, atr = campos[:10]
        nac = campos[10].strip() if len(campos) > 10 else NACS.get(n, 'ES')
        pos = pos.split(); por = pos[0] == 'POR'
        keys = ('REF','COL','MAN','SAL','SAQ','PIE') if por else ('RIT','TIR','PAS','REG','DEF','FÍS')
        out.append({'nombre': n, 'dorsal': int(d), 'posiciones': pos, 'pos': 'GK' if por else {'CIE':'DF','ALA':'MF','PIV':'FW'}[pos[0]],
                    'nac': nac, 'nacido': 2026 - int(edad), 'pie': pie, 'gr': int(gr), 'potencial': int(pot),
                    'valor': int(val) / 1e6, 'sueldo': int(sue) / 1000, 'atributos': dict(zip(keys, map(int, atr.split())))})
    return out

# zonas geográficas: 1 Norte/Galicia, 2 Noreste (Cataluña-Aragón-Navarra-País Vasco),
# 3 Centro (Madrid-Castilla y León-Castilla-La Mancha-Extremadura), 4 Levante (Valencia-Murcia),
# 5 Sur (Andalucía-Ceuta-Melilla), 6 Islas (Canarias-Baleares)
ZONA_P = {
 'Illes Balears Palma Futsal':6,'Barça A':2,'Jaén Paraíso Interior FS':5,'O Parrulo Ferrol FS':1,
 'Inter JP Financial':3,'Sur Seeds El Ejido FS':5,'Quesos El Hidalgo Manzanares FS':3,
 'ElPozo Murcia Costa Cálida':4,'Servigroup Peñíscola':4,'Viña Albali Valdepeñas':3,
 'Jimbee Cartagena Costa Cálida':4,'Córdoba Patrimonio de la Humanidad':5,'Noia Portus Apostoli':1,
 'CA Osasuna Magna':2,'Catgas Energía A':2,'Wanapix':2,
 'Alzira FS':4,'Barça Atlétic':2,'Burela FS':1,'CD Avanza Jaén':5,'CD Leganés FS':3,
 'Ciudad de Móstoles FS':3,'ElPozo Ciudad de Murcia':4,'Entrerríos Zaragoza':2,'Gasifred Atlético':6,
 'Mataró Futsal':2,'Melistar Futsal':5,'Sala 5 Martorell':2,'Union África Ceutí':5,
 'Xerez Toyota Nimauto':5,'Zambu Pinatar':4,'C.F.S Ribera Navarra':2,
}
ZONA_2B = [1,2,2,3,5,6]                                   # grupos 1..6 de Segunda B
ZONA_3A = [2,2,3,3,1,2,2,1,3,2,6,6,4,4,4,3,5,5,6,2,1,3,5]  # 23 grupos de Tercera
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
    for _j in jug:
        _av=AVATARES.get(_j['nombre'])
        if _av:
            _a=dict(_av); _a['c1']=c1; _a['c2']=None; _a['mood']='normal'
            _j['avatar']=_a
    clubes.append({'id': cid, 'nombre': nombre, 'nombre_corto': CORTOS[cid][0], 'corto': CORTOS[cid][1], 'c1': c1, 'c2': c2, 'valoracion': val,
                   'puntos': puntos, 'zona': ZONA_P.get(nombre, 1), 'logo': escudo(cid) or LOGOS.get(cid), 'estadio': PISTAS[cid][0], 'ciudad': PISTAS[cid][1], 'aforo': PISTAS[cid][2], **presupuesto(cid), **equipaciones(cid), 'jugadores': jug})

# palmarés real (clave: títulos)
COMPS = [('league','Liga Prime Futsal'),('cup','Copa de España'),('sc','Supercopa de España'),('kingcup','Copa del Rey'),
         ('ucl','UEFA Futsal Champions League'),('cwc','Recopa de Europa'),('ic','Copa Intercontinental'),
         ('seg','Segunda División')]
# logos de competición (los usa la cabecera de la pantalla de competición)
COMP_LOGOS = {
 'league': 'https://cdn.resfu.com/media/img/league_logos/primera-division-futbolsala.png?size=120x&lossy=1',
 'cup': 'https://cdn.resfu.com/media/img/league_logos/copa-espana-futsal.png?size=120x&lossy=1',
 'sc': 'https://cdn.resfu.com/media/img/league_logos/rfef-super-copa-espa%C3%B1a-futbol-.png?size=120x&lossy=1',
}
def pal(*n): return {k: v for (k, _), v in zip(COMPS, n) if v}
PALMARES = {'inter': pal(14,11,14,3,5), 'barca': pal(8,7,4,8,4), 'elpozo': pal(5,4,6,2,0,1), 'jimbee': pal(2,0,3,0,1),
            'jaen': pal(0,4), 'servigroup': pal(0,1), 'illes': pal(0,0,0,0,3,0,2)}
for c in clubes:
    c['palmares'] = next((v for k, v in PALMARES.items() if c['id'].startswith(k)), {})
# títulos de Segunda División (id del club: veces)
TITULOS_SEG = {'burela-fs':2, 'servigroup-peniscola':1, 'noia-portus-apostoli':1, 'wanapix':1, 'vina-albali-valdepenas':1,
           'alzira-fs':1, 'elpozo-ciudad-de-murcia':1, 'barca-atletic':1, 'c-f-s-ribera-navarra':1, 'o-parrulo-ferrol-fs':1}
# campeones desaparecidos
HIST = [{'nombre': n, 'logo': escudo(i), 'palmares': p} for n, i, p in (
    ('Playas de Castellón FS','hist-playas',pal(2,3,0,0,2)), ('CLM Talavera','hist-talavera',pal(2,1)),
    ('Caja Segovia FS','hist-segovia',dict(pal(1,3,3), seg=2)), ('Marsanz Torrejón','hist-marsanz',pal(1,2)),
    ('Pinturas Lepanto Zaragoza','hist-lepanto',pal(1,1)), ('Maspalomas Sol de Europa','hist-maspalomas',pal(1,1)))]
# campeones de Segunda que no están en el juego
LNFS = 'https://cdn-clientes.besoccerapps.com/lnfs/shields_futsal/png/%d.png?size=75'
HIST += [{'nombre': n, 'logo': i, 'palmares': {'seg': k}} for n, i, k in (
    ('Elche CF Sala', LNFS % 6, 2), ('Gáldar FS', 'https://cdn.resfu.com/img_data/equipos/96995.png?size=120x&lossy=1', 2),
    ('Real Betis Futsal', LNFS % 12, 1))]
# campeones de Europa de fuera de España (solo Champions)
UEFA = 'https://img.uefa.com/imgml/TP/teams/logos/240x240/%d.png'
HIST += [{'nombre': n, 'logo': i if isinstance(i, str) else UEFA % i, 'palmares': {'ucl': k}} for n, i, k in (
    ('Kairat Almaty',87652,2), ('Action 21 Charleroi','https://upload.wikimedia.org/wikipedia/en/5/54/Action_21_Charleroi.png',1),
    ('Dinamo Moscú','https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cf/MFK_Dynamo_Moskva_logo.svg/250px-MFK_Dynamo_Moskva_logo.svg.png',1), ('Sinara Ekaterimburgo','https://static.flashscore.com/res/image/data/2PeJHzjl-2PmY7PLN.png',1), ('Montesilvano','https://static.flashscore.com/res/image/data/AutJQPGG-OlwHzOy7.png',1), ('Gazprom-Ugra Yugorsk','https://img.sofascore.com/api/v1/team/37764/image',1))]


# ---- divisiones inferiores (Segunda, Segunda B y Tercera) ----
# Divisiones inferiores del futsal español (Segunda, Segunda B y Tercera).
# Cada bloque empieza por [Nombre de la división]; el resto de líneas son clubes.
DIV_TEXTO = """
[Segunda División]
Alzira FS
Barça Atlétic
Burela FS
CD Avanza Jaén
CD Leganés FS
Ciudad de Móstoles FS
ElPozo Ciudad de Murcia
Entrerríos Zaragoza
Gasifred Atlético
Mataró Futsal
Melistar Futsal
Sala 5 Martorell
Union África Ceutí
Xerez Toyota Nimauto
Zambu Pinatar
C.F.S Ribera Navarra
[Segunda División B - Grupo 1]
5 Coruña FS
Albense
Atlético Benavente FS
CD Composala
CD Lugo Sala
CD Tierno Galván
FS Salamanca
Guardo
Leis Pontevedra
Noia Portus B
O Esteo
Racing de Mieres
Ribeira de Piquín
River Zamora FS
SD Xove
Vilalba FS
[Segunda División B - Grupo 2]
AD San Juan FS
Antiguoko KE
CD Pinseque
CD Tafa FS
Coras FS
EMD Cadrete Forjas Casado
Entrerríos Automatización
Ibararte FS
Juv. del Círculo Católico
Lauburu KE Ibarra
Mondrate CD
Otxartabe CD
Rioja Sala
Sala Quinto CD Futsal
Tauste FS
Zierbena CDF
[Segunda División B - Grupo 3]
AE Les Corts FS
CCR Castelldefels
CFS Ibi
Canet FS
Club Manresa FS
Colegio El Pilar Valencia
Hospitalet Bellsport
Catgas B
La Nucía
Llevant de Manacor FS
Natació Sabadell
Palma Futsal B
Picassent
Ripollet
Sant Joan Despí CFS
Ye Faky
[Segunda División B - Grupo 4]
AD Alcorcón FS
Athletic Móstoles
Bambatán Rena FS
Bargas CD
CD Albacete FS
CD El Valle
CD San Cristóbal Nuñez
CDU Loeches FS
Ciudad de Torrejón
Cobisa FS
FS El Álamo
FS Talavera
Grupo López Bolaños
Inter JP Financial FS B
Sierra San Vicente FS
Unión Tres Cantos
[Segunda División B - Grupo 5]
Atlético Mengíbar FS
Blanca FS
Bujalance FS
CDB Salvatierra
CFS Pinatar B
Crevillent FS
Dos Hermanas FS
Granada FS
Imperio Los Rosales FS
Jimbee Cartagena B
Jumilla FS
Malacitano Futsal
Moral FS
Nueva Era Melilla FS
Sporting FS Almería
Virgili de Cádiz
[Segunda División B - Grupo 6]
AD Duggi Futsal
Aguas de Teror
Agüimes
Basilea FS
CD Salesianos Tenerife
CFS Chinguaro
Cisneros
FS Bugedo
Gran Canaria FS
Juv. Los Pinos
La Salle San Ildefonso
Las Cuevecitas
Malta 97
Matanza Tenerife FS
Tenerife Iberia Toscal
[Tercera División - Grupo 1]
Arrels AE FS
CEFS Manlleu
CEFS Prosperitat
CFS Arenys de Munt
CFS La Unión Futsal
CN Caldes FS
Castellar FS
EFS Palafolls
Escola Pia Sabadell
Mataró B
Montsant FS
Olímpic Floresta FS
Racing Pineda
Rubí FS
Sant Joan de Vilassar
Sant Quirze Vallès FS
[Tercera División - Grupo 2]
Athletic Vilatorrada
Atlètic La Seu d'Urgell FS
Balaguer Comtat d'Urgell
CE Barri Riera
ENFAF
Eixample Diferoptics
Esparreguera CFS
FS Castelldefels
FS Montbui
Frederic Mistral
Futsal Lleida
Guixes Fibra FS Solsona
Salou FS
Sant Sadurní
Tecnovit Alforja
Vilomara FS
[Tercera División - Grupo 3]
AD Obispo Perelló
Aranjuez FS
Arganda Futsal
Atl. Trabenco Zarzaquemada
CDE Andrés Segovia
CDE Casco Antiguo
Ciudad Villa de Vallecas
Eurosisis
FS Diagonal
Futsala Villaverde
La Villa Móstoles
Pinar Alcorcón
Rivas Futsal
Simancas FS
Sporting Las Águilas
Sporting Morata
[Tercera División - Grupo 4]
AA Pilaristas Flex Futsal
AD Collado-Villalba
AD Escurialense
Agustiniano
CD El Valle B
Ciudad de Torrejón B
Dehesa Villalba
Educa & Play
FS Chamberí
FS San Fernando
Futsal Sanse
Lope de Vega
Parque Norte FS
San Lorenzo Abantos
Spínola Chamartín
Torrejón Sala Five-Play
[Tercera División - Grupo 5]
Alto Aller FS
Amigos Soto Barco
Arenas de Manzaneda
Avilés Sport
Concejo Valdés FS
Deportivo Laviana
Gijón Playas
Infiesto FS Futsal
La Isla de Siero FS
Lugones Rangers
Rodiles FS
Rompiente FS
Salinas
San Cucao FS
Santa Cruz
Txamón Oviedo
[Tercera División - Grupo 6]
AF Antxo
Aguraingo Oriamendi
Albardero Rivabellosa
Aurrera de Vitoria FS
Beti Araba D13 Futsal
Donipari KE
Eskoriatza
Gernikako Lagunak
Jarrilleros
Kukuyaga
Lauburu KE Ibarra B
Mamarigako FS
Oiartzun KE
Santurtzi FS
Tolosala AFKE
UFS Usansolo
[Tercera División - Grupo 7]
AD San Juan FS B
Aralar Mendi
Ardoi FS
BF Taldea
CD Anaitasuna
CD Xota FS
Cintruénigo FS
Gazte Berriak Ansoain
Ibararte B FS
Mendialdea KE
SD Alsasua
Universidad de Navarra FS
[Tercera División - Grupo 8]
AD FS Bueu
Alto do Vento FS
Cidade de Narón
Concello de Begonte FS
Gri Carballiño FS
IES Coruxo
Lugo Sala B
Marín Futsal
Os Meigallos FS
Outeiro de Rei
Pazos de Borbén FS
Pecheches FS
Poio FS
Redondela FS
Sala Ourense 2014
Sport Sala Culleredo FS
[Tercera División - Grupo 9]
Arcos de la Llana FS
CD Inter Sala
CD Ponfesala
CD Tres Columnas
FS Cuéllar Cojalba Futsal
FS Salamanca B
FS Valverde
La Bañeza FS
Racing Cuéllar
River Zamora FS B
Tierra Castellana
Trepalio León Sala
Unión Arroyo FS
Valladolid Sport Sala
Villaquilambre FS
Zarzuela del Pinar
[Tercera División - Grupo 10]
AFS Alcañiz
Ainzón
Boca Híjar
Borja FS
CD Muel FS
CD Paniza FS
Daroca
El Burgo
Exea
FS Caspe
La Unión Calatayud
Mancomunidad Altiplano
Pirineos Sagrado Corazón
Utebo FS
Wanapix Sala 10 B
Zafán
[Tercera División - Grupo 11]
CFS Gotiagua
Cruce de Arinaga
Gran Canaria B
Interisleta GC
Los Alares FS
MaspaSala
Santidad Banot
Tiñosa ADCR
Tricán Lanzarote FS
UD San Nicolás FS
Valsefutsal
[Tercera División - Grupo 12]
AD Costa Tenerife
Adeje 78
Bohemios FS
CD Tijartava Tazacorte
CFS Costa Sur
China Igueste FS
FS La Victoria
Las Cuevecitas B
Matanza Tenerife B FS
Maxola Laguna
Mensajero FS
Ronda Puerto Cruz
Sala Gomera
Sprinters FS
UD Norte
[Tercera División - Grupo 13]
AD Albatros Yecla
AD Alhama FS
Águilas FC
CD Archivel FS
CD Campos
CD El Palmar FS
CFS Capuchinos
Cieza FS
El Niño de Mula
El Puntarrón FS
FS Librilla
FS Sangonera La Verde
Futsal Mazarrón
PR7 Murcia FS
Patrulla Águila San Javier
Torre Pacheco FS
[Tercera División - Grupo 14]
Albereda de Castellón FS
Alboraya FS
Bisontes Castellón FS
CD Corbera FS
CD Santa Ana
CFS Atl. Moncadense
CFS Navarti
CFS Riba-Roja
Castillo de Requena
L'Olleria Club d'Albaida
Maristas Cullera
Maristas Valencia
Mislata FS
Peñíscola FS B
Puçol
Segorbe
Tavernes Blanques
[Tercera División - Grupo 15]
Busot
CFS Horadada
Calpe FS
Castalla
Club Cerramientos Abatibles
Elche 2012
FS Callosa
L'Alfàs del Pi FS
Novelda CF
Nueva Elda
Orihuela FS
Petrer
RC Dinamita-Albatera
San Vicente-Hércules FS
Serelles Alcoy
[Tercera División - Grupo 16]
CD Horche FS
CD Toledo FS
CFS Minaya
Ciudad de Guadalajara
Daimiel FS
EMD Sacedón
Euroarmavi Villacañas
FS Menasalbas
FS Olías del Rey
FS Santa Cruz
FS Vivocuenca
Futsal Villarrobledo
Infantes
La Celestina
UDAF Albacete
Viña Albali Valdepeñas B
[Tercera División - Grupo 17]
Alcalá de Guadaira FS
Apaga Y Vámonos
CD Benalup FS
CD Deporte y Ocio
CD Olímpic de Triana FS
CD Villalba FS
Circ. Mercantil e Industria
Cádiz Futsal
Córdoba Patrimonio B
Decorseneca CD
Hamar CD
Isleño
La Palma FS
Santaella 2010 FS
UD Alchoyano FS
UD Los Amigos
[Tercera División - Grupo 18]
AV El Torcal FS
Albolote
Algarinejo 2012 FS
At. Torre del Mar FS
Avanza Jaén FS B
Boca Juniors FS Priego
CD Vícar
Chirivel FS
Dama de Baza BM
Futsal Archidona
Gamarra FS
Granada FS B
Mancha Real FS
Poli Ejido
Torremolinos FS
UD Coineña FS
[Tercera División - Grupo 19]
AE Manacor B
Alaró FS
Alcúdia Futsal
CFS Joves d'Inca
CFS Montesión
CSE Juan de Ávila
ETB Calvià
Ibiza FS
Inter Campos FS
Muro FS
Racing Andratx FS
Sant Joan CE
Son Ferrer Futsal
Son Oliva FS
Urbanitzacions Grupo Osa
[Tercera División - Grupo 20]
AD Baños Futsal
AD Quel
Aldea FS
Camino Cienta
Cosmos FS
FS Albelda
Graccurris
Nalda
Rapid de Murillo
Sorzano
Soto Sala
Villa de Entrena
Villa de Ribafrecha
Villamediana
Yagüe FS
[Tercera División - Grupo 21]
AD Muriedas-Urrutia
AD San Miguel Cobo-Lely
Aislamientos San Felices
Castro Urdiales
El Minchón
FS Sámano
Herrera Moderno
La Folia
Montecio FS
[Tercera División - Grupo 23]
AD Casar de Cáceres
AD El Cruce Torrecillas FS
AD Granja FS
AD Madroñera
Albroksa FS
Arroyo FS
Burguillos del Cerro
CD Alfar Salvatierra
Cáceres Universidad
Ciudad Villanueva Fresno
Ciudad de Almendralejo
Colegio San José
EF Jarandilla
EF Tarayuela
Jerez Futsal
Navalmoral FS
[Tercera División - Grupo 24]
Atlético Melilla FS
Boomerang
Club Atlético Mediterráneo
Hermandad Melillense
Imperio Melilla FS
Melistar Futsal B
Nueva Era Melilla FS B
[División de Honor Catalana - Grupo 1]
Holcim CFS Montcada
Cerdanyola Vallès FC
Sport Sala Sta. Perpètua - Maskdeportes
Grups Arrahona - Nou Escorial FS
EFS Sant Julià de Ramis
Cardedeu FS
Spall CFS Ciutat de Mataró
Can Xam&Pa Futsal Pineda
Escola Pia Sabadell CE B
CFS Castellterçol
Parets FS
Inter Esportiu Malgrat-Sils CFS
Blanesport 83, F.S.
Montornès Futbol Sala AE
[División de Honor Catalana - Grupo 2]
Gràcia Futbol Sala Club
Badia Futsal Monistrol
Penya Esplugues AE
Les Corts Esportiu Futsal B
Sizen Badalona Futsal Iris
Alisis Real Estate Molins 99 CFS
FS Prat Advantis
Alheña Club Esportiu
Thotsala Futbol Sala Sant Adrià Besòs
Fundació Terrassa FC 1906
Boscosants FS
Espanyol FS JM
Acció Sant Martí Assoc CC
Ribera Digital Futsal Vicentí - Castellbell
[División de Honor Catalana - Grupo 3]
Palau d'Anglesola Futbol Sala
Maristes Montserrat Lleida CE
CFS Nutricor Linyola
Sumisertech Almacelles
Huracans Transpais La Selva
Cipte Alcanar FS
Futsal Valls
Amposta FS
CEFS Fonollosa
Priorat Nord
Ponent Futsal Alcarràs
Ilerdagua CFS Pardinyes
FS Vinyols-Grup Arbo
Escola Futb. Sala Cervera
"""

# logos reales de los clubes (nombre exacto del club -> URL)
DIV_LOGOS = {
 'Gràcia Futbol Sala Club': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000656023_graciafs_200x200.png',
 'Badia Futsal Monistrol': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000484978_FUTSAL_MONISTROL_2016_ASSOC.ESP._copia.png',
 'Penya Esplugues AE': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000662686_penyaesplugues_200x200.png',
 'Les Corts Esportiu Futsal B': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000921827_15503_Les_Corts_Esp_Futsal_200.png',
 'Sizen Badalona Futsal Iris': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001188122_15339_FUTSAL_IRIS_D.png',
 'Alisis Real Estate Molins 99 CFS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000595390_molins_200x200.png',
 'FS Prat Advantis': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000663932_fsprat_200x200.png',
 'Alheña Club Esportiu': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000661366_alhena_200x200.png',
 'Thotsala Futbol Sala Sant Adrià Besòs': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001283310_thot.jpg',
 'Fundació Terrassa FC 1906': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000988633_TERRASSAFCnou.png',
 'Boscosants FS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000971685_bsb.jpg',
 'Espanyol FS JM': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001113642_logo_CEJMSG.jpg',
 'Acció Sant Martí Assoc CC': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000005012_Accio%202009-2010.png',
 'Ribera Digital Futsal Vicentí - Castellbell': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001028171_logo_futsal_vicenti.png',
 "Palau d'Anglesola Futbol Sala": 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000820683_fs_anglesola_200.png',
 'Maristes Montserrat Lleida CE': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000063310_ESCUT_CLUB_ESPORTIU_MARISTES_MONTSERRAT_LLEIDA.png',
 'CFS Nutricor Linyola': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000971713_Escut_cfs_contorn_vermell__1_.png',
 'Sumisertech Almacelles': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000963466_16912_Almancelles_FS_200.png',
 'Huracans Transpais La Selva': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000795442_huracans_200x200.png',
 'Cipte Alcanar FS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001188078_16948_LES_CASES_B.png',
 'Futsal Valls': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000665031_futsalvalls_200x200.png',
 'Amposta FS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000277068_escudo_fondo_blanco.png',
 'CEFS Fonollosa': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001050509_FONOLLOSA.png',
 'Priorat Nord': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000936802_6489_priorat_nord_cf_200x200.png',
 'Ponent Futsal Alcarràs': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000889706_ponentfsalqasr_200.png',
 'Ilerdagua CFS Pardinyes': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001025829_futbol_sala_pardinyes_sense_fx_rast.png',
 'FS Vinyols-Grup Arbo': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001041122_ESCUT_BO.png',
 'Escola Futb. Sala Cervera': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001051802_ppp.png',

 'Holcim CFS Montcada': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000861974_montcadafs_200.png',
 'Cerdanyola Vallès FC': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000741456_cerdanyolafc_200x200.png',
 'Sport Sala Sta. Perpètua - Maskdeportes': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001239327_SALAPERPET.jpg',
 'Grups Arrahona - Nou Escorial FS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001229748_ARRAHONA.jpg',
 'EFS Sant Julià de Ramis': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000967703_00100_0000949880_01_Logotip_santjulia_futbolsala_color.png',
 'Cardedeu FS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000958720_7125_CardedeuFS_200.png',
 'Spall CFS Ciutat de Mataró': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001268563_mataro.PNG',
 'Can Xam&Pa Futsal Pineda': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001188245_16427_PINEDA.png',
 'Escola Pia Sabadell CE B': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000484938_ESCOLA_PIA_SABADELL,_C.E._copia.png',
 'CFS Castellterçol': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001188142_15606_CASTELLTER_OL_B.png',
 'Parets FS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0000756520_paretsfs_200x200.png',
 'Inter Esportiu Malgrat-Sils CFS': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001001266_1._Escudo_oficial_sin_fondo.png',
 'Blanesport 83, F.S.': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001069481_blaness.png',
 'Montornès Futbol Sala AE': 'https://files.fcf.cat/escudos/clubes/escudos/00100_0001188170_19196_MONTORNES_B.png',

 'Alzira FS': 'https://cdn.resfu.com/img_data/equipos/108903.png?size=120x&lossy=1',
 'Barça Atlétic': 'https://cdn.resfu.com/img_data/equipos/5172.png?size=120x&lossy=1',
 'Burela FS': 'https://cdn.resfu.com/img_data/equipos/3094.png?size=120x&lossy=1',
 'CD Avanza Jaén': 'https://cdn.resfu.com/img_data/equipos/153125.png?size=120x&lossy=1',
 'CD Leganés FS': 'https://cdn.resfu.com/img_data/equipos/5196.png?size=120x&lossy=1',
 'Ciudad de Móstoles FS': 'https://cdn.resfu.com/img_data/equipos/8038.png?size=120x&lossy=1',
 'ElPozo Ciudad de Murcia': 'https://cdn.resfu.com/img_data/equipos/3105.png?size=120x&lossy=1',
 'Entrerríos Zaragoza': 'https://cdn.resfu.com/img_data/equipos/8008.png?size=120x&lossy=1',
 'Gasifred Atlético': 'https://cdn.resfu.com/img_data/equipos/4160.png?size=120x&lossy=1',
 'Mataró Futsal': 'https://cdn.resfu.com/img_data/equipos/69596.png?size=120x&lossy=1',
 'Melistar Futsal': 'https://cdn.resfu.com/img_data/equipos/8369.png?size=120x&lossy=1',
 'Sala 5 Martorell': 'https://cdn.resfu.com/img_data/equipos/107592.png?size=120x&lossy=1',
 'Union África Ceutí': 'https://cdn.resfu.com/img_data/equipos/11126.png?size=120x&lossy=1',
 'Xerez Toyota Nimauto': 'https://cdn.resfu.com/img_data/equipos/41261.png?size=120x&lossy=1',
 'Zambu Pinatar': 'https://cdn.resfu.com/img_data/equipos/8222.png?size=120x&lossy=1',
 'C.F.S Ribera Navarra': 'https://cdn-clientes.besoccerapps.com/lnfs/shields_futsal/png/17.png?size=120',
 'River Zamora FS': 'https://cdn.resfu.com/img_data/equipos/142450.png?size=120x&lossy=1',
 'Jimbee Cartagena B': 'https://cdn.resfu.com/img_data/equipos/173103.png?size=120x&lossy=1',
 '5 Coruña FS': 'https://cdn.resfu.com/img_data/equipos/142488.png?size=120x&lossy=1',
 'Albense': 'https://cdn.resfu.com/img_data/equipos/4187.png?size=120x&lossy=1',
 'Atlético Benavente FS': 'https://cdn.resfu.com/img_data/equipos/8172.png?size=120x&lossy=1',
 'CD Composala': 'https://cdn.resfu.com/img_data/equipos/173095.png?size=120x&lossy=1',
 'CD Lugo Sala': 'https://cdn.resfu.com/img_data/equipos/142489.png?size=120x&lossy=1',
 'CD Tierno Galván': 'https://cdn.resfu.com/img_data/equipos/54732.png?size=120x&lossy=1',
 'FS Salamanca': 'https://cdn.resfu.com/img_data/equipos/54731.png?size=120x&lossy=1',
 'Guardo': 'https://cdn.resfu.com/img_data/equipos/22237.png?size=120x&lossy=1',
 'Leis Pontevedra': 'https://cdn.resfu.com/img_data/equipos/8443.png?size=120x&lossy=1',
 'Noia Portus B': 'https://cdn.resfu.com/img_data/equipos/142504.png?size=120x&lossy=1',
 'O Esteo': 'https://cdn.resfu.com/img_data/equipos/8337.png?size=120x&lossy=1',
 'Racing de Mieres': 'https://cdn.resfu.com/img_data/equipos/58222.png?size=120x&lossy=1',
 'Ribeira de Piquín': 'https://cdn.resfu.com/img_data/equipos/8342.png?size=120x&lossy=1',
 'SD Xove': 'https://cdn.resfu.com/img_data/equipos/8344.png?size=120x&lossy=1',
 'Vilalba FS': 'https://cdn.resfu.com/img_data/equipos/69625.png?size=120x&lossy=1',
 'AD San Juan FS': 'https://cdn.resfu.com/img_data/equipos/112526.png?size=120x&lossy=1',
 'AD San Juan FS B': 'https://cdn.resfu.com/img_data/equipos/112526.png?size=120x&lossy=1',
 'Antiguoko KE': 'https://cdn.resfu.com/img_data/equipos/7662.png?size=120x&lossy=1',
 'CD Pinseque': 'https://cdn.resfu.com/img_data/equipos/8014.png?size=120x&lossy=1',
 'CD Tafa FS': 'https://cdn.resfu.com/img_data/equipos/8158.png?size=120x&lossy=1',
 'Coras FS': 'https://cdn.resfu.com/img_data/equipos/173096.png?size=120x&lossy=1',
 'EMD Cadrete Forjas Casado': 'https://cdn.resfu.com/img_data/equipos/108714.png?size=120x&lossy=1',
 'Entrerríos Automatización': 'https://cdn.resfu.com/img_data/equipos/30767.png?size=120x&lossy=1',
 'Ibararte FS': 'https://cdn.resfu.com/img_data/equipos/22239.png?size=120x&lossy=1',
 'Juv. del Círculo Católico': 'https://cdn.resfu.com/img_data/equipos/103873.png?size=120x&lossy=1',
 'Lauburu KE Ibarra': 'https://cdn.resfu.com/img_data/equipos/3185.png?size=120x&lossy=1',
 'Mondrate CD': 'https://cdn.resfu.com/img_data/equipos/143428.png?size=120x&lossy=1',
 'Otxartabe CD': 'https://cdn.resfu.com/img_data/equipos/112053.png?size=120x&lossy=1',
 'Rioja Sala': 'https://cdn.resfu.com/img_data/equipos/41239.png?size=120x&lossy=1',
 'Sala Quinto CD Futsal': 'https://cdn.resfu.com/img_data/equipos/8184.png?size=120x&lossy=1',
 'Tauste FS': 'https://cdn.resfu.com/img_data/equipos/8192.png?size=120x&lossy=1',
 'Zierbena CDF': 'https://cdn.resfu.com/img_data/equipos/8016.png?size=120x&lossy=1',
 'AE Les Corts FS': 'https://cdn.resfu.com/img_data/equipos/69615.png?size=120x&lossy=1',
 'CCR Castelldefels': 'https://cdn.resfu.com/img_data/equipos/30819.png?size=120x&lossy=1',
 'CFS Ibi': 'https://cdn.resfu.com/img_data/equipos/108209.png?size=120x&lossy=1',
 'Canet FS': 'https://cdn.resfu.com/img_data/equipos/3132.png?size=120x&lossy=1',
 'Club Manresa FS': 'https://cdn.resfu.com/img_data/equipos/8031.png?size=120x&lossy=1',
 'Colegio El Pilar Valencia': 'https://cdn.resfu.com/img_data/equipos/144063.png?size=120x&lossy=1',
 'Hospitalet Bellsport': 'https://cdn.resfu.com/img_data/equipos/3142.png?size=120x&lossy=1',
 'Catgas B': 'https://cdn.resfu.com/img_data/equipos/112057.png?size=120x&lossy=1',
 'La Nucía': 'https://cdn.resfu.com/img_data/equipos/108866.png?size=120x&lossy=1',
 'Llevant de Manacor FS': 'https://cdn.resfu.com/img_data/equipos/173100.png?size=120x&lossy=1',
 'Natació Sabadell': 'https://cdn.resfu.com/img_data/equipos/69616.png?size=120x&lossy=1',
 'Palma Futsal B': 'https://cdn.resfu.com/img_data/equipos/164425.png?size=120x&lossy=1',
 'Picassent': 'https://cdn.resfu.com/img_data/equipos/52795.png?size=120x&lossy=1',
 'Ripollet': 'https://cdn.resfu.com/img_data/equipos/3128.png?size=120x&lossy=1',
 'Sant Joan Despí CFS': 'https://cdn.resfu.com/img_data/equipos/173101.png?size=120x&lossy=1',
 'Ye Faky': 'https://cdn.resfu.com/img_data/equipos/8259.png?size=120x&lossy=1',
 'AD Alcorcón FS': 'https://cdn.resfu.com/img_data/equipos/8095.png?size=120x&lossy=1',
 'Athletic Móstoles': 'https://cdn.resfu.com/img_data/equipos/142430.png?size=120x&lossy=1',
 'Bambatán Rena FS': 'https://cdn.resfu.com/img_data/equipos/144628.png?size=120x&lossy=1',
 'Bargas CD': 'https://cdn.resfu.com/img_data/equipos/30742.png?size=120x&lossy=1',
 'CD Albacete FS': 'https://cdn.resfu.com/img_data/equipos/108202.png?size=120x&lossy=1',
 'CD El Valle': 'https://cdn.resfu.com/img_data/equipos/112058.png?size=120x&lossy=1',
 'CD San Cristóbal Nuñez': 'https://cdn.resfu.com/img_data/equipos/151878.png?size=120x&lossy=1',
 'CDU Loeches FS': 'https://cdn.resfu.com/img_data/equipos/1577.png?size=120x&lossy=1',
 'Ciudad de Torrejón': 'https://cdn.resfu.com/img_data/equipos/142440.png?size=120x&lossy=1',
 'Cobisa FS': 'https://cdn.resfu.com/img_data/equipos/30617.png?size=120x&lossy=1',
 'FS El Álamo': 'https://cdn.resfu.com/img_data/equipos/8108.png?size=120x&lossy=1',
 'FS Talavera': 'https://cdn.resfu.com/img_data/equipos/11122.png?size=120x&lossy=1',
 'Grupo López Bolaños': 'https://cdn.resfu.com/img_data/equipos/30828.png?size=120x&lossy=1',
 'Inter JP Financial FS B': 'https://cdn.resfu.com/img_data/equipos/103891.png?size=120x&lossy=1',
 'Sierra San Vicente FS': 'https://cdn.resfu.com/img_data/equipos/97505.png?size=120x&lossy=1',
 'Unión Tres Cantos': 'https://cdn.resfu.com/img_data/equipos/3174.png?size=120x&lossy=1',
 'Atlético Mengíbar FS': 'https://cdn.resfu.com/img_data/equipos/22230.png?size=120x&lossy=1',
 'Blanca FS': 'https://cdn.resfu.com/img_data/equipos/8231.png?size=120x&lossy=1',
 'Bujalance FS': 'https://cdn.resfu.com/img_data/equipos/4159.png?size=120x&lossy=1',
 'CDB Salvatierra': 'https://cdn.resfu.com/img_data/equipos/173104.png?size=120x&lossy=1',
 'CFS Pinatar B': 'https://cdn.resfu.com/img_data/equipos/112063.png?size=120x&lossy=1',
 'Crevillent FS': 'https://cdn.resfu.com/img_data/equipos/173105.png?size=120x&lossy=1',
 'Dos Hermanas FS': 'https://cdn.resfu.com/img_data/equipos/41346.png?size=120x&lossy=1',
 'Granada FS': 'https://cdn.resfu.com/img_data/equipos/139554.png?size=120x&lossy=1',
 'Imperio Los Rosales FS': 'https://cdn.resfu.com/img_data/equipos/168150.png?size=120x&lossy=1',
 'Jumilla FS': 'https://cdn.resfu.com/img_data/equipos/3112.png?size=120x&lossy=1',
 'Malacitano Futsal': 'https://cdn.resfu.com/img_data/equipos/153127.png?size=120x&lossy=1',
 'Moral FS': 'https://cdn.resfu.com/img_data/equipos/139135.png?size=120x&lossy=1',
 'Nueva Era Melilla FS': 'https://cdn.resfu.com/img_data/equipos/145099.png?size=120x&lossy=1',
 'Sporting FS Almería': 'https://cdn.resfu.com/img_data/equipos/108909.png?size=120x&lossy=1',
 'Virgili de Cádiz': 'https://cdn.resfu.com/img_data/equipos/69690.png?size=120x&lossy=1',
 'AD Duggi Futsal': 'https://cdn.resfu.com/img_data/equipos/8058.png?size=120x&lossy=1',
 'Aguas de Teror': 'https://cdn.resfu.com/img_data/equipos/5421.png?size=120x&lossy=1',
 'Agüimes': 'https://cdn.resfu.com/img_data/equipos/3206.png?size=120x&lossy=1',
 'Basilea FS': 'https://cdn.resfu.com/img_data/equipos/153431.png?size=120x&lossy=1',
 'CD Salesianos Tenerife': 'https://cdn.resfu.com/img_data/equipos/111245.png?size=120x&lossy=1',
 'CFS Chinguaro': 'https://cdn.resfu.com/img_data/equipos/30966.png?size=120x&lossy=1',
 'Cisneros': 'https://cdn.resfu.com/img_data/equipos/145286.png?size=120x&lossy=1',
 'FS Bugedo': 'https://cdn.resfu.com/img_data/equipos/121825.png?size=120x&lossy=1',
 'Gran Canaria FS': 'https://cdn.resfu.com/img_data/equipos/22224.png?size=120x&lossy=1',
 'Juv. Los Pinos': 'https://cdn.resfu.com/img_data/equipos/142525.png?size=120x&lossy=1',
 'La Salle San Ildefonso': 'https://cdn.resfu.com/img_data/equipos/164449.png?size=120x&lossy=1',
 'Las Cuevecitas': 'https://cdn.resfu.com/img_data/equipos/8055.png?size=120x&lossy=1',
 'Malta 97': 'https://cdn.resfu.com/img_data/equipos/4251.png?size=120x&lossy=1',
 'Matanza Tenerife FS': 'https://cdn.resfu.com/img_data/equipos/8212.png?size=120x&lossy=1',
 'Tenerife Iberia Toscal': 'https://cdn.resfu.com/img_data/equipos/89603.png?size=120x&lossy=1',
 'Arrels AE FS': 'https://cdn.resfu.com/img_data/equipos/69606.png?size=120x&lossy=1',
 'CEFS Manlleu': 'https://cdn.resfu.com/img_data/equipos/92052.png?size=120x&lossy=1',
 'CEFS Prosperitat': 'https://cdn.resfu.com/img_data/equipos/106329.png?size=120x&lossy=1',
 'CFS Arenys de Munt': 'https://cdn.resfu.com/img_data/equipos/8063.png?size=120x&lossy=1',
 'CFS La Unión Futsal': 'https://cdn.resfu.com/img_data/equipos/8246.png?size=120x&lossy=1',
 'CN Caldes FS': 'https://cdn.resfu.com/img_data/equipos/69788.png?size=120x&lossy=1',
 'Castellar FS': 'https://cdn.resfu.com/img_data/equipos/152574.png?size=120x&lossy=1',
 'EFS Palafolls': 'https://cdn.resfu.com/img_data/equipos/107222.png?size=120x&lossy=1',
 'Escola Pia Sabadell': 'https://cdn.resfu.com/img_data/equipos/103881.png?size=120x&lossy=1',
 'Mataró B': 'https://cdn.resfu.com/img_data/equipos/41146.png?size=120x&lossy=1',
 'Montsant FS': 'https://cdn.resfu.com/img_data/equipos/69597.png?size=120x&lossy=1',
 'Olímpic Floresta FS': 'https://cdn.resfu.com/img_data/equipos/173221.png?size=120x&lossy=1',
 'Racing Pineda': 'https://cdn.resfu.com/img_data/equipos/30784.png?size=120x&lossy=1',
 'Rubí FS': 'https://cdn.resfu.com/img_data/equipos/8376.png?size=120x&lossy=1',
 'Sant Joan de Vilassar': 'https://cdn.resfu.com/img_data/equipos/107584.png?size=120x&lossy=1',
 'Athletic Vilatorrada': 'https://cdn.resfu.com/img_data/equipos/41096.png?size=120x&lossy=1',
 'Atlètic La Seu d\'Urgell FS': 'https://cdn.resfu.com/img_data/equipos/173227.png?size=120x&lossy=1',
 'CE Barri Riera': 'https://cdn.resfu.com/img_data/equipos/173224.png?size=120x&lossy=1',
 'ENFAF': 'https://cdn.resfu.com/img_data/equipos/99535.png?size=120x&lossy=1',
 'Eixample Diferoptics': 'https://cdn.resfu.com/img_data/equipos/41029.png?size=120x&lossy=1',
 'Esparreguera CFS': 'https://cdn.resfu.com/img_data/equipos/8082.png?size=120x&lossy=1',
 'Atlètic La Seu d\'Urgell FS': 'https://cdn.resfu.com/img_data/equipos/173227.png?size=120x&lossy=1',
 'FS Castelldefels': 'https://cdn.resfu.com/img_data/equipos/173226.png?size=120x&lossy=1',
 'FS Montbui': 'https://cdn.resfu.com/img_data/equipos/173225.png?size=120x&lossy=1',
 'Frederic Mistral': 'https://cdn.resfu.com/img_data/equipos/21999.png?size=120x&lossy=1',
 'Futsal Lleida': 'https://cdn.resfu.com/img_data/equipos/107589.png?size=120x&lossy=1',
 'Guixes Fibra FS Solsona': 'https://cdn.resfu.com/img_data/equipos/139147.png?size=120x&lossy=1',
 'Salou FS': 'https://cdn.resfu.com/img_data/equipos/8028.png?size=120x&lossy=1',
 'Sant Sadurní': 'https://cdn.resfu.com/img_data/equipos/74935.png?size=120x&lossy=1',
 'Tecnovit Alforja': 'https://cdn.resfu.com/img_data/equipos/22013.png?size=120x&lossy=1',
 'Vilomara FS': 'https://cdn.resfu.com/img_data/equipos/41205.png?size=120x&lossy=1',
 'AD Obispo Perelló': 'https://cdn.resfu.com/img_data/equipos/139226.png?size=120x&lossy=1',
 'Aranjuez FS': 'https://cdn.resfu.com/img_data/equipos/172704.png?size=120x&lossy=1',
 'Arganda Futsal': 'https://cdn.resfu.com/img_data/equipos/172699.png?size=120x&lossy=1',
 'Atl. Trabenco Zarzaquemada': 'https://cdn.resfu.com/img_data/equipos/172700.png?size=120x&lossy=1',
 'CDE Andrés Segovia': 'https://cdn.resfu.com/img_data/equipos/172698.png?size=120x&lossy=1',
 'CDE Casco Antiguo': 'https://cdn.resfu.com/img_data/equipos/8113.png?size=120x&lossy=1',
 'Ciudad Villa de Vallecas': 'https://cdn.resfu.com/img_data/equipos/142443.png?size=120x&lossy=1',
 'Eurosisis': 'https://cdn.resfu.com/img_data/equipos/172709.png?size=120x&lossy=1',
 'FS Diagonal': 'https://cdn.resfu.com/img_data/equipos/143458.png?size=120x&lossy=1',
 'Futsala Villaverde': 'https://cdn.resfu.com/img_data/equipos/142431.png?size=120x&lossy=1',
 'La Villa Móstoles': 'https://cdn.resfu.com/img_data/equipos/172705.png?size=120x&lossy=1',
 'Pinar Alcorcón': 'https://cdn.resfu.com/img_data/equipos/172701.png?size=120x&lossy=1',
 'Rivas Futsal': 'https://cdn.resfu.com/img_data/equipos/8099.png?size=120x&lossy=1',
 'Simancas FS': 'https://cdn.resfu.com/img_data/equipos/3173.png?size=120x&lossy=1',
 'Sporting Las Águilas': 'https://cdn.resfu.com/img_data/equipos/172707.png?size=120x&lossy=1',
 'Sporting Morata': 'https://cdn.resfu.com/img_data/equipos/172702.png?size=120x&lossy=1',
 'AA Pilaristas Flex Futsal': 'https://cdn.resfu.com/img_data/equipos/8045.png?size=120x&lossy=1',
 'AD Collado-Villalba': 'https://cdn.resfu.com/img_data/equipos/173002.png?size=120x&lossy=1',
 'AD Escurialense': 'https://cdn.resfu.com/img_data/equipos/8110.png?size=120x&lossy=1',
 'Agustiniano': 'https://cdn.resfu.com/img_data/equipos/152500.png?size=120x&lossy=1',
 'CD El Valle B': 'https://cdn.resfu.com/img_data/equipos/173001.png?size=120x&lossy=1',
 'Ciudad de Torrejón B': 'https://cdn.resfu.com/img_data/equipos/173005.png?size=120x&lossy=1',
 'Educa & Play': 'https://cdn.resfu.com/img_data/equipos/173003.png?size=120x&lossy=1',
 'FS Chamberí': 'https://cdn.resfu.com/img_data/equipos/173000.png?size=120x&lossy=1',
 'FS San Fernando': 'https://cdn.resfu.com/img_data/equipos/173004.png?size=120x&lossy=1',
 'Futsal Sanse': 'https://cdn.resfu.com/img_data/equipos/164924.png?size=120x&lossy=1',
 'Lope de Vega': 'https://cdn.resfu.com/img_data/equipos/142445.png?size=120x&lossy=1',
 'Parque Norte FS': 'https://cdn.resfu.com/img_data/equipos/172999.png?size=120x&lossy=1',
 'San Lorenzo Abantos': 'https://cdn.resfu.com/img_data/equipos/152501.png?size=120x&lossy=1',
 'Spínola Chamartín': 'https://cdn.resfu.com/img_data/equipos/142441.png?size=120x&lossy=1',
 'Torrejón Sala Five-Play': 'https://cdn.resfu.com/img_data/equipos/22227.png?size=120x&lossy=1',
 'Alto Aller FS': 'https://cdn.resfu.com/img_data/equipos/173206.png?size=120x&lossy=1',
 'Amigos Soto Barco': 'https://cdn.resfu.com/img_data/equipos/58190.png?size=120x&lossy=1',
 'Arenas de Manzaneda': 'https://cdn.resfu.com/img_data/equipos/69925.png?size=120x&lossy=1',
 'Avilés Sport': 'https://cdn.resfu.com/img_data/equipos/58194.png?size=120x&lossy=1',
 'Concejo Valdés FS': 'https://cdn.resfu.com/img_data/equipos/58234.png?size=120x&lossy=1',
 'Deportivo Laviana': 'https://cdn.resfu.com/img_data/equipos/58214.png?size=120x&lossy=1',
 'Gijón Playas': 'https://cdn.resfu.com/img_data/equipos/58198.png?size=120x&lossy=1',
 'Infiesto FS Futsal': 'https://cdn.resfu.com/img_data/equipos/8136.png?size=120x&lossy=1',
 'La Isla de Siero FS': 'https://cdn.resfu.com/img_data/equipos/58237.png?size=120x&lossy=1',
 'Lugones Rangers': 'https://cdn.resfu.com/img_data/equipos/58266.png?size=120x&lossy=1',
 'Rodiles FS': 'https://cdn.resfu.com/img_data/equipos/153255.png?size=120x&lossy=1',
 'Rompiente FS': 'https://cdn.resfu.com/img_data/equipos/58204.png?size=120x&lossy=1',
 'Salinas': 'https://cdn.resfu.com/img_data/equipos/58294.png?size=120x&lossy=1',
 'San Cucao FS': 'https://cdn.resfu.com/img_data/equipos/138575.png?size=120x&lossy=1',
 'Santa Cruz': 'https://cdn.resfu.com/img_data/equipos/173213.png?size=120x&lossy=1',
 'Txamón Oviedo': 'https://cdn.resfu.com/img_data/equipos/58210.png?size=120x&lossy=1',
 'AF Antxo': 'https://cdn.resfu.com/img_data/equipos/140993.png?size=120x&lossy=1',
 'Aguraingo Oriamendi': 'https://cdn.resfu.com/img_data/equipos/172597.png?size=120x&lossy=1',
 'Atlètic La Seu d\'Urgell FS': 'https://cdn.resfu.com/img_data/equipos/173227.png?size=120x&lossy=1',
 'Balaguer Comtat d\'Urgell': 'https://cdn.resfu.com/img_data/equipos/41107.png?size=120x&lossy=1',
 'Albardero Rivabellosa': 'https://cdn.resfu.com/img_data/equipos/172602.png?size=120x&lossy=1',
 'Aurrera de Vitoria FS': 'https://cdn.resfu.com/img_data/equipos/22240.png?size=120x&lossy=1',
 'Beti Araba D13 Futsal': 'https://cdn.resfu.com/img_data/equipos/172596.png?size=120x&lossy=1',
 'Donipari KE': 'https://cdn.resfu.com/img_data/equipos/172599.png?size=120x&lossy=1',
 'Eskoriatza': 'https://cdn.resfu.com/img_data/equipos/139150.png?size=120x&lossy=1',
 'Gernikako Lagunak': 'https://cdn.resfu.com/img_data/equipos/143430.png?size=120x&lossy=1',
 'Jarrilleros': 'https://cdn.resfu.com/img_data/equipos/143429.png?size=120x&lossy=1',
 'Kukuyaga': 'https://cdn.resfu.com/img_data/equipos/121539.png?size=120x&lossy=1',
 'Mamarigako FS': 'https://cdn.resfu.com/img_data/equipos/172600.png?size=120x&lossy=1',
 'Oiartzun KE': 'https://cdn.resfu.com/img_data/equipos/172601.png?size=120x&lossy=1',
 'Santurtzi FS': 'https://cdn.resfu.com/img_data/equipos/8145.png?size=120x&lossy=1',
 'Tolosala AFKE': 'https://cdn.resfu.com/img_data/equipos/140995.png?size=120x&lossy=1',
 'UFS Usansolo': 'https://cdn.resfu.com/img_data/equipos/172598.png?size=120x&lossy=1',
 'Aralar Mendi': 'https://cdn.resfu.com/img_data/equipos/142428.png?size=120x&lossy=1',
 'Ardoi FS': 'https://cdn.resfu.com/img_data/equipos/173646.png?size=120x&lossy=1',
 'BF Taldea': 'https://cdn.resfu.com/img_data/equipos/173643.png?size=120x&lossy=1',
 'CD Anaitasuna': 'https://cdn.resfu.com/img_data/equipos/142426.png?size=120x&lossy=1',
 'Cintruénigo FS': 'https://cdn.resfu.com/img_data/equipos/142424.png?size=120x&lossy=1',
 'Gazte Berriak Ansoain': 'https://cdn.resfu.com/img_data/equipos/8161.png?size=120x&lossy=1',
 'Ibararte B FS': 'https://cdn.resfu.com/img_data/equipos/142427.png?size=120x&lossy=1',
 'Mendialdea KE': 'https://cdn.resfu.com/img_data/equipos/173644.png?size=120x&lossy=1',
 'SD Alsasua': 'https://cdn.resfu.com/img_data/equipos/173645.png?size=120x&lossy=1',
 'Universidad de Navarra FS': 'https://cdn.resfu.com/img_data/equipos/8160.png?size=120x&lossy=1',
 'AD FS Bueu': 'https://cdn.resfu.com/img_data/equipos/8397.png?size=120x&lossy=1',
 'Alto do Vento FS': 'https://cdn.resfu.com/img_data/equipos/173212.png?size=120x&lossy=1',
 'Cidade de Narón': 'https://cdn.resfu.com/img_data/equipos/7981.png?size=120x&lossy=1',
 'Concello de Begonte FS': 'https://cdn.resfu.com/img_data/equipos/142490.png?size=120x&lossy=1',
 'Gri Carballiño FS': 'https://cdn.resfu.com/img_data/equipos/108235.png?size=120x&lossy=1',
 'IES Coruxo': 'https://cdn.resfu.com/img_data/equipos/142500.png?size=120x&lossy=1',
 'Lugo Sala B': 'https://cdn.resfu.com/img_data/equipos/173210.png?size=120x&lossy=1',
 'Marín Futsal': 'https://cdn.resfu.com/img_data/equipos/173207.png?size=120x&lossy=1',
 'Os Meigallos FS': 'https://cdn.resfu.com/img_data/equipos/173211.png?size=120x&lossy=1',
 'Outeiro de Rei': 'https://cdn.resfu.com/img_data/equipos/142492.png?size=120x&lossy=1',
 'Pazos de Borbén FS': 'https://cdn.resfu.com/img_data/equipos/8396.png?size=120x&lossy=1',
 'Pecheches FS': 'https://cdn.resfu.com/img_data/equipos/173209.png?size=120x&lossy=1',
 'Poio FS': 'https://cdn.resfu.com/img_data/equipos/173208.png?size=120x&lossy=1',
 'Redondela FS': 'https://cdn.resfu.com/img_data/equipos/153259.png?size=120x&lossy=1',
 'Sala Ourense 2014': 'https://cdn.resfu.com/img_data/equipos/66496.png?size=120x&lossy=1',
 'Sport Sala Culleredo FS': 'https://cdn.resfu.com/img_data/equipos/108229.png?size=120x&lossy=1',
 'Arcos de la Llana FS': 'https://cdn.resfu.com/img_data/equipos/168202.png?size=120x&lossy=1',
 'CD Inter Sala': 'https://cdn.resfu.com/img_data/equipos/172603.png?size=120x&lossy=1',
 'CD Ponfesala': 'https://cdn.resfu.com/img_data/equipos/172604.png?size=120x&lossy=1',
 'CD Tres Columnas': 'https://cdn.resfu.com/img_data/equipos/8177.png?size=120x&lossy=1',
 'FS Cuéllar Cojalba Futsal': 'https://cdn.resfu.com/img_data/equipos/8179.png?size=120x&lossy=1',
 'FS Salamanca B': 'https://cdn.resfu.com/img_data/equipos/151879.png?size=120x&lossy=1',
 'FS Valverde': 'https://cdn.resfu.com/img_data/equipos/172606.png?size=120x&lossy=1',
 'Racing Cuéllar': 'https://cdn.resfu.com/img_data/equipos/55213.png?size=120x&lossy=1',
 'River Zamora FS B': 'https://cdn.resfu.com/img_data/equipos/172605.png?size=120x&lossy=1',
 'Tierra Castellana': 'https://cdn.resfu.com/img_data/equipos/108885.png?size=120x&lossy=1',
 'Trepalio León Sala': 'https://cdn.resfu.com/img_data/equipos/172607.png?size=120x&lossy=1',
 'Unión Arroyo FS': 'https://cdn.resfu.com/img_data/equipos/8178.png?size=120x&lossy=1',
 'Valladolid Sport Sala': 'https://cdn.resfu.com/img_data/equipos/172609.png?size=120x&lossy=1',
 'Villaquilambre FS': 'https://cdn.resfu.com/img_data/equipos/172608.png?size=120x&lossy=1',
 'Zarzuela del Pinar': 'https://cdn.resfu.com/img_data/equipos/55204.png?size=120x&lossy=1',
 'AFS Alcañiz': 'https://cdn.resfu.com/img_data/equipos/173253.png?size=120x&lossy=1',
 'Ainzón': 'https://cdn.resfu.com/img_data/equipos/29579.png?size=120x&lossy=1',
 'Boca Híjar': 'https://cdn.resfu.com/img_data/equipos/97501.png?size=120x&lossy=1',
 'Borja FS': 'https://cdn.resfu.com/img_data/equipos/139139.png?size=120x&lossy=1',
 'CD Muel FS': 'https://cdn.resfu.com/img_data/equipos/173254.png?size=120x&lossy=1',
 'CD Paniza FS': 'https://cdn.resfu.com/img_data/equipos/153260.png?size=120x&lossy=1',
 'Daroca': 'https://cdn.resfu.com/img_data/equipos/40926.png?size=120x&lossy=1',
 'El Burgo': 'https://cdn.resfu.com/img_data/equipos/40944.png?size=120x&lossy=1',
 'Exea': 'https://cdn.resfu.com/img_data/equipos/69644.png?size=120x&lossy=1',
 'FS Caspe': 'https://cdn.resfu.com/img_data/equipos/69643.png?size=120x&lossy=1',
 'La Unión Calatayud': 'https://cdn.resfu.com/img_data/equipos/30772.png?size=120x&lossy=1',
 'Mancomunidad Altiplano': 'https://cdn.resfu.com/img_data/equipos/139136.png?size=120x&lossy=1',
 'Pirineos Sagrado Corazón': 'https://cdn.resfu.com/img_data/equipos/97528.png?size=120x&lossy=1',
 'Utebo FS': 'https://cdn.resfu.com/img_data/equipos/139138.png?size=120x&lossy=1',
 'Wanapix Sala 10 B': 'https://cdn.resfu.com/img_data/equipos/173252.png?size=120x&lossy=1',
 'Zafán': 'https://cdn.resfu.com/img_data/equipos/40966.png?size=120x&lossy=1',
 'CFS Gotiagua': 'https://cdn.resfu.com/img_data/equipos/8201.png?size=120x&lossy=1',
 'Cruce de Arinaga': 'https://cdn.resfu.com/img_data/equipos/22249.png?size=120x&lossy=1',
 'Gran Canaria B': 'https://cdn.resfu.com/img_data/equipos/144591.png?size=120x&lossy=1',
 'Interisleta GC': 'https://cdn.resfu.com/img_data/equipos/173432.png?size=120x&lossy=1',
 'Los Alares FS': 'https://cdn.resfu.com/img_data/equipos/173431.png?size=120x&lossy=1',
 'MaspaSala': 'https://cdn.resfu.com/img_data/equipos/142516.png?size=120x&lossy=1',
 'Santidad Banot': 'https://cdn.resfu.com/img_data/equipos/142522.png?size=120x&lossy=1',
 'Tiñosa ADCR': 'https://cdn.resfu.com/img_data/equipos/138581.png?size=120x&lossy=1',
 'UD San Nicolás FS': 'https://cdn.resfu.com/img_data/equipos/173430.png?size=120x&lossy=1',
 'Valsefutsal': 'https://cdn.resfu.com/img_data/equipos/142517.png?size=120x&lossy=1',
 'AD Costa Tenerife': 'https://cdn.resfu.com/img_data/equipos/173729.png?size=120x&lossy=1',
 'Adeje 78': 'https://cdn.resfu.com/img_data/equipos/26929.png?size=120x&lossy=1',
 'Bohemios FS': 'https://cdn.resfu.com/img_data/equipos/8219.png?size=120x&lossy=1',
 'CD Tijartava Tazacorte': 'https://cdn.resfu.com/img_data/equipos/173732.png?size=120x&lossy=1',
 'CFS Costa Sur': 'https://cdn.resfu.com/img_data/equipos/8215.png?size=120x&lossy=1',
 'China Igueste FS': 'https://cdn.resfu.com/img_data/equipos/22245.png?size=120x&lossy=1',
 'FS La Victoria': 'https://cdn.resfu.com/img_data/equipos/27469.png?size=120x&lossy=1',
 'Las Cuevecitas B': 'https://cdn.resfu.com/img_data/equipos/173728.png?size=120x&lossy=1',
 'Matanza Tenerife B FS': 'https://cdn.resfu.com/img_data/equipos/173735.png?size=120x&lossy=1',
 'Maxola Laguna': 'https://cdn.resfu.com/img_data/equipos/173734.png?size=120x&lossy=1',
 'Mensajero FS': 'https://cdn.resfu.com/img_data/equipos/173733.png?size=120x&lossy=1',
 'Sala Gomera': 'https://cdn.resfu.com/img_data/equipos/173730.png?size=120x&lossy=1',
 'Sprinters FS': 'https://cdn.resfu.com/img_data/equipos/173731.png?size=120x&lossy=1',
 'UD Norte': 'https://cdn.resfu.com/img_data/equipos/173727.png?size=120x&lossy=1',
 'AD Albatros Yecla': 'https://cdn.resfu.com/img_data/equipos/8225.png?size=120x&lossy=1',
 'AD Alhama FS': 'https://cdn.resfu.com/img_data/equipos/108710.png?size=120x&lossy=1',
 'Águilas FC': 'https://cdn.resfu.com/img_data/equipos/144058.png?size=120x&lossy=1',
 'CD Archivel FS': 'https://cdn.resfu.com/img_data/equipos/172949.png?size=120x&lossy=1',
 'CD Campos': 'https://cdn.resfu.com/img_data/equipos/144059.png?size=120x&lossy=1',
 'CD El Palmar FS': 'https://cdn.resfu.com/img_data/equipos/8232.png?size=120x&lossy=1',
 'CFS Capuchinos': 'https://cdn.resfu.com/img_data/equipos/5218.png?size=120x&lossy=1',
 'Cieza FS': 'https://cdn.resfu.com/img_data/equipos/108222.png?size=120x&lossy=1',
 'El Niño de Mula': 'https://cdn.resfu.com/img_data/equipos/153263.png?size=120x&lossy=1',
 'El Puntarrón FS': 'https://cdn.resfu.com/img_data/equipos/112064.png?size=120x&lossy=1',
 'FS Librilla': 'https://cdn.resfu.com/img_data/equipos/8223.png?size=120x&lossy=1',
 'FS Sangonera La Verde': 'https://cdn.resfu.com/img_data/equipos/153261.png?size=120x&lossy=1',
 'Futsal Mazarrón': 'https://cdn.resfu.com/img_data/equipos/172948.png?size=120x&lossy=1',
 'PR7 Murcia FS': 'https://cdn.resfu.com/img_data/equipos/172952.png?size=120x&lossy=1',
 'Patrulla Águila San Javier': 'https://cdn.resfu.com/img_data/equipos/144060.png?size=120x&lossy=1',
 'Torre Pacheco FS': 'https://cdn.resfu.com/img_data/equipos/97514.png?size=120x&lossy=1',
 'Albereda de Castellón FS': 'https://cdn.resfu.com/img_data/equipos/173288.png?size=120x&lossy=1',
 'Alboraya FS': 'https://cdn.resfu.com/img_data/equipos/8243.png?size=120x&lossy=1',
 'Bisontes Castellón FS': 'https://cdn.resfu.com/img_data/equipos/96993.png?size=120x&lossy=1',
 'CD Corbera FS': 'https://cdn.resfu.com/img_data/equipos/173289.png?size=120x&lossy=1',
 'CD Santa Ana': 'https://cdn.resfu.com/img_data/equipos/118896.png?size=120x&lossy=1',
 'CFS Atl. Moncadense': 'https://cdn.resfu.com/img_data/equipos/173286.png?size=120x&lossy=1',
 'CFS Navarti': 'https://cdn.resfu.com/img_data/equipos/83500.png?size=120x&lossy=1',
 'CFS Riba-Roja': 'https://cdn.resfu.com/img_data/equipos/69949.png?size=120x&lossy=1',
 'Castillo de Requena': 'https://cdn.resfu.com/img_data/equipos/116276.png?size=120x&lossy=1',
 'Maristas Cullera': 'https://cdn.resfu.com/img_data/equipos/69965.png?size=120x&lossy=1',
 'Maristas Valencia': 'https://cdn.resfu.com/img_data/equipos/69653.png?size=120x&lossy=1',
 'Mislata FS': 'https://cdn.resfu.com/img_data/equipos/8242.png?size=120x&lossy=1',
 'Peñíscola FS B': 'https://cdn.resfu.com/img_data/equipos/173287.png?size=120x&lossy=1',
 'Puçol': 'https://cdn.resfu.com/img_data/equipos/52814.png?size=120x&lossy=1',
 'Segorbe': 'https://cdn.resfu.com/img_data/equipos/103876.png?size=120x&lossy=1',
 'Tavernes Blanques': 'https://cdn.resfu.com/img_data/equipos/69964.png?size=120x&lossy=1',
 'Busot': 'https://cdn.resfu.com/img_data/equipos/52853.png?size=120x&lossy=1',
 'CFS Horadada': 'https://cdn.resfu.com/img_data/equipos/69663.png?size=120x&lossy=1',
 'Calpe FS': 'https://cdn.resfu.com/img_data/equipos/69666.png?size=120x&lossy=1',
 'Castalla': 'https://cdn.resfu.com/img_data/equipos/52821.png?size=120x&lossy=1',
 'Club Cerramientos Abatibles': 'https://cdn.resfu.com/img_data/equipos/173290.png?size=120x&lossy=1',
 'Elche 2012': 'https://cdn.resfu.com/img_data/equipos/173292.png?size=120x&lossy=1',
 'FS Callosa': 'https://cdn.resfu.com/img_data/equipos/8250.png?size=120x&lossy=1',
 'L\'Alfàs del Pi FS': 'https://cdn.resfu.com/img_data/equipos/8253.png?size=120x&lossy=1',
 'Novelda CF': 'https://cdn.resfu.com/img_data/equipos/173293.png?size=120x&lossy=1',
 'Nueva Elda': 'https://cdn.resfu.com/img_data/equipos/69665.png?size=120x&lossy=1',
 'Orihuela FS': 'https://cdn.resfu.com/img_data/equipos/173291.png?size=120x&lossy=1',
 'Petrer': 'https://cdn.resfu.com/img_data/equipos/52852.png?size=120x&lossy=1',
 'RC Dinamita-Albatera': 'https://cdn.resfu.com/img_data/equipos/69662.png?size=120x&lossy=1',
 'San Vicente-Hércules FS': 'https://cdn.resfu.com/img_data/equipos/52826.png?size=120x&lossy=1',
 'Serelles Alcoy': 'https://cdn.resfu.com/img_data/equipos/69664.png?size=120x&lossy=1',
 'CD Horche FS': 'https://cdn.resfu.com/img_data/equipos/173215.png?size=120x&lossy=1',
 'CD Toledo FS': 'https://cdn.resfu.com/img_data/equipos/173219.png?size=120x&lossy=1',
 'CFS Minaya': 'https://cdn.resfu.com/img_data/equipos/30738.png?size=120x&lossy=1',
 'Ciudad de Guadalajara': 'https://cdn.resfu.com/img_data/equipos/103874.png?size=120x&lossy=1',
 'Daimiel FS': 'https://cdn.resfu.com/img_data/equipos/173214.png?size=120x&lossy=1',
 'EMD Sacedón': 'https://cdn.resfu.com/img_data/equipos/69678.png?size=120x&lossy=1',
 'Euroarmavi Villacañas': 'https://cdn.resfu.com/img_data/equipos/30631.png?size=120x&lossy=1',
 'FS Menasalbas': 'https://cdn.resfu.com/img_data/equipos/3161.png?size=120x&lossy=1',
 'FS Olías del Rey': 'https://cdn.resfu.com/img_data/equipos/108208.png?size=120x&lossy=1',
 'FS Santa Cruz': 'https://cdn.resfu.com/img_data/equipos/173213.png?size=120x&lossy=1',
 'FS Vivocuenca': 'https://cdn.resfu.com/img_data/equipos/139130.png?size=120x&lossy=1',
 'Futsal Villarrobledo': 'https://cdn.resfu.com/img_data/equipos/69872.png?size=120x&lossy=1',
 'Infantes': 'https://cdn.resfu.com/img_data/equipos/69672.png?size=120x&lossy=1',
 'La Celestina': 'https://cdn.resfu.com/img_data/equipos/30618.png?size=120x&lossy=1',
 'UDAF Albacete': 'https://cdn.resfu.com/img_data/equipos/139131.png?size=120x&lossy=1',
 'Viña Albali Valdepeñas B': 'https://cdn.resfu.com/img_data/equipos/139133.png?size=120x&lossy=1',
 'Alcalá de Guadaira FS': 'https://cdn.resfu.com/img_data/equipos/4239.png?size=120x&lossy=1',
 'Apaga Y Vámonos': 'https://cdn.resfu.com/img_data/equipos/41311.png?size=120x&lossy=1',
 'CD Benalup FS': 'https://cdn.resfu.com/img_data/equipos/77574.png?size=120x&lossy=1',
 'CD Deporte y Ocio': 'https://cdn.resfu.com/img_data/equipos/144584.png?size=120x&lossy=1',
 'CD Villalba FS': 'https://cdn.resfu.com/img_data/equipos/8281.png?size=120x&lossy=1',
 'Circ. Mercantil e Industria': 'https://cdn.resfu.com/img_data/equipos/41353.png?size=120x&lossy=1',
 'Cádiz Futsal': 'https://cdn.resfu.com/img_data/equipos/172956.png?size=120x&lossy=1',
 'Córdoba Patrimonio B': 'https://cdn.resfu.com/img_data/equipos/144585.png?size=120x&lossy=1',
 'Decorseneca CD': 'https://cdn.resfu.com/img_data/equipos/139951.png?size=120x&lossy=1',
 'Hamar CD': 'https://cdn.resfu.com/img_data/equipos/172955.png?size=120x&lossy=1',
 'Isleño': 'https://cdn.resfu.com/img_data/equipos/30848.png?size=120x&lossy=1',
 'La Palma FS': 'https://cdn.resfu.com/img_data/equipos/69691.png?size=120x&lossy=1',
 'Santaella 2010 FS': 'https://cdn.resfu.com/img_data/equipos/22231.png?size=120x&lossy=1',
 'UD Alchoyano FS': 'https://cdn.resfu.com/img_data/equipos/8287.png?size=120x&lossy=1',
 'UD Los Amigos': 'https://cdn.resfu.com/img_data/equipos/172954.png?size=120x&lossy=1',
 'AV El Torcal FS': 'https://cdn.resfu.com/img_data/equipos/112999.png?size=120x&lossy=1',
 'Albolote': 'https://cdn.resfu.com/img_data/equipos/160205.png?size=120x&lossy=1',
 'Algarinejo 2012 FS': 'https://cdn.resfu.com/img_data/equipos/8002.png?size=120x&lossy=1',
 'At. Torre del Mar FS': 'https://cdn.resfu.com/img_data/equipos/172961.png?size=120x&lossy=1',
 'Avanza Jaén FS B': 'https://cdn.resfu.com/img_data/equipos/172962.png?size=120x&lossy=1',
 'Boca Juniors FS Priego': 'https://cdn.resfu.com/img_data/equipos/95433.png?size=120x&lossy=1',
 'CD Vícar': 'https://cdn.resfu.com/img_data/equipos/7998.png?size=120x&lossy=1',
 'Chirivel FS': 'https://cdn.resfu.com/img_data/equipos/172964.png?size=120x&lossy=1',
 'Dama de Baza BM': 'https://cdn.resfu.com/img_data/equipos/77559.png?size=120x&lossy=1',
 'Futsal Archidona': 'https://cdn.resfu.com/img_data/equipos/172963.png?size=120x&lossy=1',
 'Gamarra FS': 'https://cdn.resfu.com/img_data/equipos/172960.png?size=120x&lossy=1',
 'Granada FS B': 'https://cdn.resfu.com/img_data/equipos/172959.png?size=120x&lossy=1',
 'Mancha Real FS': 'https://cdn.resfu.com/img_data/equipos/8294.png?size=120x&lossy=1',
 'Poli Ejido': 'https://cdn.resfu.com/img_data/equipos/144586.png?size=120x&lossy=1',
 'Torremolinos FS': 'https://cdn.resfu.com/img_data/equipos/8306.png?size=120x&lossy=1',
 'UD Coineña FS': 'https://cdn.resfu.com/img_data/equipos/5221.png?size=120x&lossy=1',
 'AE Manacor B': 'https://cdn.resfu.com/img_data/equipos/172613.png?size=120x&lossy=1',
 'Alaró FS': 'https://cdn.resfu.com/img_data/equipos/8312.png?size=120x&lossy=1',
 'Alcúdia Futsal': 'https://cdn.resfu.com/img_data/equipos/172611.png?size=120x&lossy=1',
 'CFS Joves d\'Inca': 'https://cdn.resfu.com/img_data/equipos/105916.png?size=120x&lossy=1',
 'CFS Montesión': 'https://cdn.resfu.com/img_data/equipos/8319.png?size=120x&lossy=1',
 'CSE Juan de Ávila': 'https://cdn.resfu.com/img_data/equipos/153267.png?size=120x&lossy=1',
 'ETB Calvià': 'https://cdn.resfu.com/img_data/equipos/108200.png?size=120x&lossy=1',
 'Ibiza FS': 'https://cdn.resfu.com/img_data/equipos/139123.png?size=120x&lossy=1',
 'Inter Campos FS': 'https://cdn.resfu.com/img_data/equipos/172612.png?size=120x&lossy=1',
 'Muro FS': 'https://cdn.resfu.com/img_data/equipos/108197.png?size=120x&lossy=1',
 'Racing Andratx FS': 'https://cdn.resfu.com/img_data/equipos/69911.png?size=120x&lossy=1',
 'Sant Joan CE': 'https://cdn.resfu.com/img_data/equipos/172614.png?size=120x&lossy=1',
 'Son Ferrer Futsal': 'https://cdn.resfu.com/img_data/equipos/30813.png?size=120x&lossy=1',
 'Son Oliva FS': 'https://cdn.resfu.com/img_data/equipos/30025.png?size=120x&lossy=1',
 'AD Quel': 'https://cdn.resfu.com/img_data/equipos/41244.png?size=120x&lossy=1',
 'Aldea FS': 'https://cdn.resfu.com/img_data/equipos/108196.png?size=120x&lossy=1',
 'Camino Cienta': 'https://cdn.resfu.com/img_data/equipos/41245.png?size=120x&lossy=1',
 'Cosmos FS': 'https://cdn.resfu.com/img_data/equipos/41240.png?size=120x&lossy=1',
 'FS Albelda': 'https://cdn.resfu.com/img_data/equipos/30797.png?size=120x&lossy=1',
 'Graccurris': 'https://cdn.resfu.com/img_data/equipos/8323.png?size=120x&lossy=1',
 'Nalda': 'https://cdn.resfu.com/img_data/equipos/8334.png?size=120x&lossy=1',
 'Rapid de Murillo': 'https://cdn.resfu.com/img_data/equipos/173627.png?size=120x&lossy=1',
 'Sorzano': 'https://cdn.resfu.com/img_data/equipos/41241.png?size=120x&lossy=1',
 'Soto Sala': 'https://cdn.resfu.com/img_data/equipos/142452.png?size=120x&lossy=1',
 'Villa de Entrena': 'https://cdn.resfu.com/img_data/equipos/29618.png?size=120x&lossy=1',
 'Villa de Ribafrecha': 'https://cdn.resfu.com/img_data/equipos/142451.png?size=120x&lossy=1',
 'Villamediana': 'https://cdn.resfu.com/img_data/equipos/173626.png?size=120x&lossy=1',
 'Yagüe FS': 'https://cdn.resfu.com/img_data/equipos/173625.png?size=120x&lossy=1',
 'AD Muriedas-Urrutia': 'https://cdn.resfu.com/img_data/equipos/8389.png?size=120x&lossy=1',
 'AD San Miguel Cobo-Lely': 'https://cdn.resfu.com/img_data/equipos/28951.png?size=120x&lossy=1',
 'Aislamientos San Felices': 'https://cdn.resfu.com/img_data/equipos/40985.png?size=120x&lossy=1',
 'Castro Urdiales': 'https://cdn.resfu.com/img_data/equipos/4182.png?size=120x&lossy=1',
 'El Minchón': 'https://cdn.resfu.com/img_data/equipos/69724.png?size=120x&lossy=1',
 'FS Sámano': 'https://cdn.resfu.com/img_data/equipos/78542.png?size=120x&lossy=1',
 'Herrera Moderno': 'https://cdn.resfu.com/img_data/equipos/142454.png?size=120x&lossy=1',
 'La Folia': 'https://cdn.resfu.com/img_data/equipos/40986.png?size=120x&lossy=1',
 'Montecio FS': 'https://cdn.resfu.com/img_data/equipos/173623.png?size=120x&lossy=1',
 'AD Casar de Cáceres': 'https://cdn.resfu.com/img_data/equipos/69583.png?size=120x&lossy=1',
 'AD El Cruce Torrecillas FS': 'https://cdn.resfu.com/img_data/equipos/8361.png?size=120x&lossy=1',
 'AD Granja FS': 'https://cdn.resfu.com/img_data/equipos/99441.png?size=120x&lossy=1',
 'AD Madroñera': 'https://cdn.resfu.com/img_data/equipos/8360.png?size=120x&lossy=1',
 'Albroksa FS': 'https://cdn.resfu.com/img_data/equipos/173007.png?size=120x&lossy=1',
 'Arroyo FS': 'https://cdn.resfu.com/img_data/equipos/173006.png?size=120x&lossy=1',
 'Burguillos del Cerro': 'https://cdn.resfu.com/img_data/equipos/99442.png?size=120x&lossy=1',
 'CD Alfar Salvatierra': 'https://cdn.resfu.com/img_data/equipos/153268.png?size=120x&lossy=1',
 'Cáceres Universidad': 'https://cdn.resfu.com/img_data/equipos/103889.png?size=120x&lossy=1',
 'Ciudad Villanueva Fresno': 'https://cdn.resfu.com/img_data/equipos/41234.png?size=120x&lossy=1',
 'Ciudad de Almendralejo': 'https://cdn.resfu.com/img_data/equipos/69579.png?size=120x&lossy=1',
 'Colegio San José': 'https://cdn.resfu.com/img_data/equipos/80399.png?size=120x&lossy=1',
 'EF Jarandilla': 'https://cdn.resfu.com/img_data/equipos/108689.png?size=120x&lossy=1',
 'EF Tarayuela': 'https://cdn.resfu.com/img_data/equipos/30829.png?size=120x&lossy=1',
 'Jerez Futsal': 'https://cdn.resfu.com/img_data/equipos/41229.png?size=120x&lossy=1',
 'Navalmoral FS': 'https://cdn.resfu.com/img_data/equipos/5204.png?size=120x&lossy=1',
 'Boomerang': 'https://cdn.resfu.com/img_data/equipos/142633.png?size=120x&lossy=1',
 'Melistar Futsal B': 'https://cdn.resfu.com/img_data/equipos/142635.png?size=120x&lossy=1',
 'Sant Quirze Vallès FS': 'https://admin.asturfutsal.es/clubes/logos/40x40/bl1664189135284.png',
 'Dehesa Villalba': 'https://cdn.resfu.com/img_data/equipos/142432.png?size=120x&lossy=1',
 'Lauburu KE Ibarra B': 'https://cdn.resfu.com/img_data/equipos/3185.png?size=120x&lossy=1',
 'CD Xota FS': 'https://cdn.resfu.com/img_data/escudos/medium/8159.jpg?size=120x&lossy=1',
 'La Bañeza FS': 'https://cdn.resfu.com/img_data/equipos/112014.png?size=120x&lossy=1',
 'Tricán Lanzarote FS': 'https://cdn.resfu.com/img_data/equipos/22248.png?size=120x&lossy=1',
 'Ronda Puerto Cruz': 'https://cdn.resfu.com/img_data/equipos/142526.png?size=120x&lossy=1',
 'L\'Olleria Club d\'Albaida': 'https://cdn.resfu.com/img_data/equipos/69654.png?size=120x&lossy=1',
 'CD Olímpic de Triana FS': 'https://cdn.resfu.com/img_data/equipos/8286.png?size=120x&lossy=1',
 'Urbanitzacions Grupo Osa': 'https://cdn.resfu.com/img_data/equipos/139124.png?size=120x&lossy=1',
 'AD Baños Futsal': 'https://cdn.resfu.com/img_data/equipos/8331.png?size=120x&lossy=1',
 'Atlético Melilla FS': 'https://cdn.resfu.com/img_data/escudos/medium/175770.jpg?size=120x&lossy=1',
 'Club Atlético Mediterráneo': 'https://cdn.resfu.com/img_data/escudos/medium/175769.jpg?size=120x&lossy=1',
 'Hermandad Melillense': 'https://cdn.resfu.com/img_data/escudos/medium/175768.jpg?size=120x&lossy=1',
 'Imperio Melilla FS': 'https://cdn.resfu.com/img_data/escudos/medium/175767.jpg?size=120x&lossy=1',
 'Nueva Era Melilla FS B': 'https://cdn.resfu.com/img_data/escudos/medium/175766.jpg?size=120x&lossy=1',
}

def leer_divisiones():
    out, actual = [], None
    for linea in DIV_TEXTO.strip().splitlines():
        t = linea.strip()
        if not t:
            continue
        if t.startswith('[') and t.endswith(']'):
            actual = [t[1:-1], []]
            out.append(actual)
        elif actual is not None and t not in actual[1]:
            actual[1].append(t)
    return [(n, c) for n, c in out]
def _slug(t):
    import unicodedata, re
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')
PALETA = [('#c8102e','#ffffff'),('#0a4595','#ffffff'),('#00843d','#ffffff'),('#f2c200','#1a1a1a'),
          ('#e35205','#ffffff'),('#5b2d8e','#ffffff'),('#00a3ad','#ffffff'),('#111111','#f2c200'),
          ('#ffffff','#0a4595'),('#8a1538','#ffffff'),('#6cace4','#111111'),('#d50032','#111111')]
NIVEL = {'Segunda División': (64, 72), 'Segunda División B': (56, 62), 'Tercera División': (36, 46), 'División de Honor Catalana': (42, 50)}
# División de Honor Catalana (3 grupos de 14): nombre|pabellón|ciudad|aforo|color1|color2
DH_CAT = {
 1: '''Holcim CFS Montcada|Pavelló Municipal Miquel Poblet|Montcada i Reixac|700|D32F2F|FFFFFF
Cerdanyola Vallès FC|Pavelló Municipal Can Xarau|Cerdanyola del Vallès|800|1B5E20|FFFFFF
Sport Sala Sta. Perpètua - Maskdeportes|Pavelló Municipal d'Esports Santa Perpètua|Santa Perpètua de Mogoda|600|D32F2F|111111
Grups Arrahona - Nou Escorial FS|Pavelló Municipal del Nord|Sabadell|900|FFFFFF|004B87
EFS Sant Julià de Ramis|Pavelló Municipal de Sant Julià de Ramis|Sant Julià de Ramis|400|111111|FFD100
Cardedeu FS|Pavelló Municipal d'Esports de Cardedeu|Cardedeu|550|D32F2F|FFD100
Spall CFS Ciutat de Mataró|Pavelló Municipal Teresa Maria Roca|Mataró|1000|D32F2F|111111
Can Xam&Pa Futsal Pineda|Pavelló Municipal Nino Buscató|Pineda de Mar|700|D32F2F|FFFFFF
Escola Pia Sabadell CE B|Pavelló Escola Pia Sabadell (Can Colapi)|Sabadell|500|007A33|FFFFFF
CFS Castellterçol|Pavelló Municipal de Castellterçol|Castellterçol|400|007A33|FFD100
Parets FS|Pavelló Municipal Joaquim Rodríguez|Parets del Vallès|650|D32F2F|FFD100
Inter Esportiu Malgrat-Sils CFS|Pavelló Municipal Germans Margall|Malgrat de Mar|750|003399|111111
Blanesport 83, F.S.|Ciutat Esportiva de Blanes|Blanes|1200|D32F2F|FFFFFF
Montornès Futbol Sala AE|Pavelló Municipal Sorli Emocions|Montornès del Vallès|600|007A33|FFFFFF''',
 2: '''Gràcia Futbol Sala Club|Poliesportiu Municipal Camp del Ferro|Barcelona|700|FFFFFF|D32F2F
Badia Futsal Monistrol|Pavelló Municipal de Badia del Vallès|Badia del Vallès|600|004B87|D32F2F
Penya Esplugues AE|CEM Les Moreres|Esplugues de Llobregat|800|004B87|D32F2F
Les Corts Esportiu Futsal B|Poliesportiu Municipal de l'Illa Diagonal|Barcelona|600|007A33|FFFFFF
Sizen Badalona Futsal Iris|Poliesportiu Municipal Casagemes - Albert Esteve|Badalona|500|003399|FFD100
Alisis Real Estate Molins 99 CFS|Poliesportiu Municipal de La Sínia|Molins de Rei|600|004B87|111111
FS Prat Advantis|CEM Julio Méndez|El Prat de Llobregat|800|00428C|FFFFFF
Alheña Club Esportiu|Pavelló Municipal de Santa Coloma de Cervelló|Santa Coloma de Cervelló|500|D32F2F|111111
Thotsala Futbol Sala Sant Adrià Besòs|Poliesportiu Municipal Marina Besòs|Sant Adrià de Besòs|650|111111|D32F2F
Fundació Terrassa FC 1906|Pavelló Municipal Can Jofresa|Terrassa|850|D32F2F|FFFFFF
Boscosants FS|Pavelló Col·legi Sant Joan Bosco - Salesians Horta|Barcelona|400|111111|FFFFFF
Espanyol FS JM|Poliesportiu Municipal de Sant Joan Despí|Sant Joan Despí|500|111111|FFFFFF
Acció Sant Martí Assoc CC|Pavelló CEM Bon Pastor|Barcelona|550|FFD100|111111
Ribera Digital Futsal Vicentí - Castellbell|Pavelló Municipal de Sant Vicenç de Castellet|Sant Vicenç de Castellet|500|FFD100|111111''',
 3: '''Palau d'Anglesola Futbol Sala|Pavelló Poliesportiu Municipal del Palau d'Anglesola|Palau d'Anglesola|450|111111|FFFFFF
Maristes Montserrat Lleida CE|Pavelló Col·legi Maristes Montserrat|Lleida|500|004B87|FFFFFF
CFS Nutricor Linyola|Pavelló Poliesportiu Municipal de Linyola|Linyola|450|003399|FFFFFF
Sumisertech Almacelles|Pavelló Poliesportiu Municipal d'Almacelles|Almacelles|600|D32F2F|FFFFFF
Huracans Transpais La Selva|Pavelló Municipal d'Esports de La Selva del Camp|La Selva del Camp|650|111111|FFD100
Cipte Alcanar FS|Pavelló Poliesportiu Municipal d'Alcanar|Alcanar|550|D32F2F|FFFFFF
Futsal Valls|Pavelló Joana Ballart|Valls|850|D32F2F|111111
Amposta FS|Pavelló Municipal d'Esports d'Amposta|Amposta|900|111111|D32F2F
CEFS Fonollosa|Pavelló Poliesportiu Municipal de Fonollosa|Fonollosa|400|FFD100|111111
Priorat Nord|Pavelló Poliesportiu Municipal de Cornudella de Montsant|Cornudella de Montsant|400|D32F2F|111111
Ponent Futsal Alcarràs|Pavelló Poliesportiu Municipal d'Alcarràs|Alcarràs|650|0055A4|FFFFFF
Ilerdagua CFS Pardinyes|Pavelló Municipal de Pardinyes|Lleida|600|FFD100|111111
FS Vinyols-Grup Arbo|Pavelló Poliesportiu Municipal de Vinyols i els Arcs|Vinyols i els Arcs|450|FFD100|007A33
Escola Futb. Sala Cervera|Pavelló Poliesportiu Municipal de Cervera|Cervera|600|007A33|FFD100''',
}
DH_CAT = {g: {f.split('|')[0]: f.split('|') for f in t.splitlines()} for g, t in DH_CAT.items()}
LOGO_DIV = {
 'Segunda División': 'https://cdn.resfu.com/media/img/league_logos/segunda-division-futsal.png?size=120x&lossy=1',
 'Segunda División B': 'https://cdn.resfu.com/media/img/league_logos/segunda-division-b-futsal.png?size=120x&lossy=1',
 'Tercera División': 'https://admin.asturfutsal.es/clubes/log-competicion/tercera-8.jpg'}
# filiales: club dependiente -> primer equipo (por nombre). No pueden ascender ni jugar la Copa.
FILIALES = {
 'Barça Atlétic': 'Barça A',
 'ElPozo Ciudad de Murcia': 'ElPozo Murcia Costa Cálida',
 'Noia Portus B': 'Noia Portus Apostoli',
 'Entrerríos Automatización': 'Entrerríos Zaragoza',
 'Catgas B': 'Catgas Energía A',
 'Escola Pia Sabadell CE B': 'Escola Pia Sabadell',
 'Les Corts Esportiu Futsal B': 'AE Les Corts FS',
 'Palma Futsal B': 'Illes Balears Palma Futsal',
 'Inter JP Financial FS B': 'Inter JP Financial',
 'Moral FS': 'Viña Albali Valdepeñas',
 'CFS Pinatar B': 'Zambu Pinatar',
 'Jimbee Cartagena B': 'Jimbee Cartagena Costa Cálida',
 'Peñíscola FS B': 'Servigroup Peñíscola',
 'Wanapix Sala 10 B': 'Wanapix',
 'Viña Albali Valdepeñas B': 'Viña Albali Valdepeñas',
 'Córdoba Patrimonio B': 'Córdoba Patrimonio de la Humanidad',
 'Granada FS B': 'Granada FS',
 'Avanza Jaén FS B': 'CD Avanza Jaén',
 'Mataró B': 'Mataró Futsal',
 'Melistar Futsal B': 'Melistar Futsal',
 'Nueva Era Melilla FS B': 'Nueva Era Melilla FS',
 'Ibararte B FS': 'Ibararte FS',
 'Lauburu KE Ibarra B': 'Lauburu KE Ibarra',
 'FS Salamanca B': 'FS Salamanca',
 'River Zamora FS B': 'River Zamora FS',
 'Lugo Sala B': 'CD Lugo Sala',
 'Las Cuevecitas B': 'Las Cuevecitas',
 'Matanza Tenerife B FS': 'Matanza Tenerife FS',
 'Gran Canaria B': 'Gran Canaria FS',
 'CD El Valle B': 'CD El Valle',
 'AE Manacor B': 'Llevant de Manacor FS',
 'AD San Juan FS B': 'AD San Juan FS',
 'CD Xota FS': 'CA Osasuna Magna',
 'Ciudad de Torrejón B': 'Ciudad de Torrejón',
}
# Segunda División: nombre -> (pista, ciudad, aforo, color1, color2, presupuesto min, max en millones)
B, A = '#ffffff', '#0033a0'
SEGUNDA = {
 'Alzira FS': ("Palau d'Esports d'Alzira", 'Alzira', 2800, '#0b4fa8', B, .35, .45),
 'Barça Atlétic': ('Ciutat Esportiva Joan Gamper', 'Sant Joan Despí', 1000, '#004d98', '#a50044', .4, .55),
 'Burela FS': ('Pabellón Municipal de Vista Alegre', 'Burela', 1400, '#f26a21', '#101820', .4, .5),
 'CD Avanza Jaén': ('Pabellón Municipal de La Salobreja', 'Jaén', 1400, '#0a58c8', B, .25, .35),
 'CD Leganés FS': ('Pabellón Deportivo Europa', 'Leganés', 4250, '#d50032', '#007a33', .22, .3),
 'Ciudad de Móstoles FS': ('Pabellón Eva Manguán (Villafontana)', 'Móstoles', 400, '#0057b8', B, .2, .28),
 'ElPozo Ciudad de Murcia': ('Palacio de los Deportes de Murcia', 'Murcia', 7450, '#d50032', B, .3, .4),
 'Entrerríos Zaragoza': ('Centro Deportivo Municipal La Granja', 'Zaragoza', 1000, '#0a1f44', '#f2c230', .22, .3),
 'Gasifred Atlético': ('Pabellón Polideportivo Sa Blanca Dona', 'Ibiza', 500, '#0a5bc4', B, .25, .35),
 'Mataró Futsal': ('Pavelló Teresa Maria Roca i Vallmajor', 'Mataró', 1000, '#d50032', B, .18, .25),
 'Melistar Futsal': ('Pabellón Javier Imbroda Ortiz', 'Melilla', 2900, '#00529f', '#ffcd00', .35, .48),
 'Sala 5 Martorell': ('Pabellón Deportivo Municipal de Martorell', 'Martorell', 2000, '#d50032', '#101820', .22, .3),
 'Union África Ceutí': ('Pabellón Guillermo Molina Ríos', 'Ceuta', 1000, B, '#101820', .35, .48),
 'Xerez Toyota Nimauto': ('Polideportivo José María Ruiz-Mateos', 'Jerez de la Frontera', 1650, '#1e5bc6', B, .22, .3),
 'Zambu Pinatar': ('Pabellón Príncipe de Asturias', 'San Pedro del Pinatar', 500, '#1b4fa8', '#6e1e2e', .22, .3),
 'C.F.S Ribera Navarra': ('Pabellón Ciudad de Tudela', 'Tudela', 1200, '#f26a21', '#101820', .38, .48),
}
# Segunda División B, en el orden de la lista de clubes (DIV_TEXTO): comienzo del nombre|pista|ciudad|color1|color2
SEGUNDA_B = iter('''5 Coruña|Polideportivo Barrio de las Flores|A Coruña|00529F|FFFFFF
Albense|Pabellón Municipal de Alba de Tormes|Alba de Tormes|00843D|FFFFFF
Atlético Benavente|Pabellón Municipal La Rosaleda|Benavente|004C97|FFFFFF
CD Composala|Pabellón Municipal Quiroga Palacios|Santiago de Compostela|0055A5|FFFFFF
CD Lugo Sala|Palacio Municipal de los Deportes|Lugo|D50032|FFFFFF
CD Tierno|Pabellón Lalo García|Valladolid|00843D|FFFFFF
FS Salamanca|Pabellón Municipal de La Alamedilla|Salamanca|D50032|101820
Guardo|Pabellón Municipal de Guardo|Guardo|004B87|FFCD00
Leis|Pabellón Municipal de los Deportes|Pontevedra|00529F|FFFFFF
Noia|Pabellón Municipal Agustín Mourís|Noia|FFFFFF|003DA5
O Esteo|Pabellón Municipal de A Fraga|As Pontes|004C97|FFFFFF
Racing|Polideportivo Sur de Mieres|Mieres|FFFFFF|101820
Ribeira|Pabellón Municipal Chao de Pousadoiro|Ribeira de Piquín|00843D|FFFFFF
River|Pabellón Municipal Ángel Nieto|Zamora|D50032|FFFFFF
SD Xove|Pabellón Municipal de Xove|Xove|00843D|FFFFFF
Vilalba|Pabellón Municipal de Vilalba|Vilalba|D50032|0033A0
AD San Juan|Polideportivo Agrupación Deportiva San Juan|Pamplona|00843D|FFFFFF
Antiguoko|Polideportivo Municipal Benta Berri|San Sebastián|004C97|FFFFFF
CD Pinseque|Pabellón Municipal Ángel de la Guarda|Pinseque|D50032|101820
CD Tafa|Ciudad Deportiva de Tafalla|Tafalla|004C97|FFFFFF
Coras|Pabellón Colegio Corazonistas|Zaragoza|0033A0|FFFFFF
EMD Cadrete|Pabellón Municipal de Cadrete|Cadrete|D50032|FFFFFF
Entrerríos|CDM La Granja|Zaragoza|0033A0|FFFFFF
Ibararte|Polideportivo Zubiri|Zubiri|00843D|D22630
Juv. del|Polideportivo Círculo|Burgos|00843D|FFFFFF
Lauburu|Polideportivo Belabieta|Ibarra|662D91|FFFFFF
Mondrate|Polideportivo Musakola|Arrasate|D50032|FFFFFF
Otxartabe|Polideportivo Txurdinaga|Bilbao|FF6600|101820
Rioja|Palacio de los Deportes de La Rioja|Logroño|D50032|FFFFFF
Sala Quinto|Pabellón Municipal de Quinto|Quinto|00843D|101820
Tauste|Pabellón Casa de Cultura de Tauste|Tauste|004C97|FFFFFF
Zierbena|Polideportivo Municipal de Zierbena|Zierbena|8B4513|FFFFFF
AE Les Corts|Pavelló Municipal de l'Illa Diagonal|Barcelona|00843D|FFFFFF
CCR Castelldefels|Poliesportiu Municipal Can Vinader|Castelldefels|FFCD00|0033A0
CFS Ibi|Pabellón Rubén Plaza|Ibi|D50032|FFFFFF
Canet|Pavelló Municipal de Canet de Mar|Canet de Mar|004C97|FFFFFF
Club Manresa|Pavelló Municipal del Pujolet|Manresa|D50032|FFFFFF
Colegio El Pilar|Pabellón Colegio El Pilar|Valencia|004C97|FFFFFF
Hospitalet|Poliesportiu Municipal Sergio Manzano|L'Hospitalet de Llobregat|D50032|FFFFFF
Catgas B|Pavelló Nou|Santa Coloma de Gramenet|FFFFFF|0055A5
La Nucía|Pabellón Camilo Cano|La Nucía|D50032|FFFFFF
Llevant|Pavelló Miquel Àngel Nadal|Manacor|D50032|FFFFFF
Natació|Pavelló Club Natació Sabadell|Sabadell|00529F|FFFFFF
Palma|Palau Municipal Son Moix|Palma|84BD00|101820
Picassent|Pabellón Municipal de Picassent|Picassent|004C97|FFFFFF
Ripollet|Pavelló Joan Creus|Ripollet|FFCD00|101820
Sant Joan|Poliesportiu Salvador Gimeno|Sant Joan Despí|00843D|FFFFFF
Ye Faky|Pabellón Municipal de Cocentaina|Cocentaina|D50032|101820
AD Alcorcón|Pabellón Polideportivo Los Cantos|Alcorcón|FFCD00|0033A0
Athletic|Pabellón Municipal Villafontana|Móstoles|D50032|FFFFFF
Bambat|Pabellón Municipal de Rena|Rena|00843D|FFFFFF
Bargas|Pabellón El Balcón|Bargas|004C97|FFFFFF
CD Albacete|Pabellón Universitario de Albacete|Albacete|FFFFFF|101820
CD El Valle|Pabellón Colegio El Valle Sanchinarro|Madrid|004B87|FFCD00
CD San Crist|Pabellón Municipal de San Cristóbal|Segovia|004C97|FFFFFF
CDU Loeches|Pabellón Municipal José María Peñalver|Loeches|00843D|FFFFFF
Ciudad de Torrej|Pabellón Nuria Fernández|Torrejón de Ardoz|004C97|FFFFFF
Cobisa|Pabellón Municipal de Cobisa|Cobisa|D50032|FFFFFF
FS El Álamo|Pabellón Municipal de El Álamo|El Álamo|00843D|FFFFFF
FS Talavera|Polideportivo Primero de Mayo|Talavera|00529F|FFFFFF
Grupo López|Pabellón Municipal de Fuente del Maestre|Fuente del Maestre|004C97|FFFFFF
Inter|Pabellón Fundación Montemadrid|Alcalá de Henares|004C97|FFFFFF
Sierra|Pabellón Municipal de Navamorcuende|Navamorcuende|00843D|FFFFFF
Unión Tres|Pabellón La Luz|Tres Cantos|D50032|101820
Atlético Meng|Pabellón Sebastián Moya Lorca|Mengíbar|D50032|FFFFFF
Blanca|Pabellón Municipal de Blanca|Blanca|004C97|FFFFFF
Bujalance|Pabellón José Pérez Pozuelo|Bujalance|D50032|FFFFFF
CDB Salvatierra|Pabellón Municipal de Salvatierra de los Barros|Salvatierra de los Barros|00843D|FFFFFF
CFS Pinatar|Pabellón Príncipe de Asturias|San Pedro del Pinatar|004B87|FFCD00
Crevillent|Pabellón Félix Candela|Crevillente|004C97|FFFFFF
Dos Hermanas|Pabellón Francisco de Dios Jiménez|Dos Hermanas|00843D|FFFFFF
Granada|Complejo Deportivo Núñez Blanca|Granada|D50032|FFFFFF
Imperio|Pabellón La Libertad|Ceuta|004C97|FFFFFF
Jimbee|Palacio de los Deportes de Cartagena|Cartagena|DA291C|FFFFFF
Jumilla|Pabellón Carlos García|Jumilla|00529F|FFFFFF
Malacitano|Pabellón José Luis Pérez Canca|Málaga|5BC2E7|FFFFFF
Moral|Pabellón Municipal de Moral de Calatrava|Moral de Calatrava|004B87|FFFFFF
Nueva Era|Pabellón Guillermo García Pezzi|Melilla|004C97|FFCD00
Sporting|Pabellón Municipal Rafael Florido|Almería|D50032|FFFFFF
Virgili|Complejo Deportivo Ciudad de Cádiz|Cádiz|FFCD00|0033A0
AD Duggi|Pabellón Municipal Quico Cabrera|Santa Cruz de Tenerife|004C97|FFFFFF
Aguas de Teror|Pabellón Municipal de Teror|Teror|00843D|FFFFFF
Agüimes|Pabellón Municipal de Agüimes|Agüimes|D50032|FFFFFF
Basilea|Pabellón Juan Beltrán Sierra|Las Palmas|D50032|0033A0
CD Salesianos|Pabellón Colegio Salesianos|La Orotava|D50032|FFFFFF
CFS Chinguaro|Pabellón Municipal de Güímar|Güímar|004C97|FFCD00
Cisneros|Pabellón Colegio Cisneros|La Laguna|004C97|FFFFFF
FS Bugedo|Pabellón Municipal de Tacoronte|Tacoronte|00843D|FFFFFF
Gran Canaria|Centro Insular de Deportes|Las Palmas|FFCD00|0033A0
Juv. Los Pinos|Pabellón Municipal de Los Realejos|Los Realejos|00843D|FFFFFF
La Salle|Pabellón La Salle|Santa Cruz de Tenerife|004C97|FFCD00
Las Cuevecitas|Pabellón Municipal de Candelaria|Candelaria|D50032|FFFFFF
Malta|Pabellón Félix Santana|Las Palmas|D50032|101820
Matanza|Pabellón Municipal de La Matanza|La Matanza|00843D|FFFFFF
Tenerife Iberia|Pabellón Quico Cabrera|Santa Cruz de Tenerife|00529F|FFFFFF'''.splitlines())
# aforo y presupuesto (millones) de Segunda B: [nombre, aforo, presupuesto], en el mismo orden
CATEGORIAS = json.loads(r'''{"segunda_b":[["5 Coruña FS",1000,0.065],["Albense FS",600,0.075],["Atlético Benavente FS",1100,0.125],["CD Composala",700,0.06],["CD Lugo Sala",3500,0.135],["CD Tierno Galván",800,0.065],["FS Salamanca",600,0.08],["Guardo FS",700,0.085],["Leis Pontevedra",3500,0.075],["Noia Portus B (Filial)",770,0.08],["O Esteo FS",650,0.07],["Racing de Mieres",800,0.055],["Ribeira de Piquín",400,0.05],["River Zamora FS",1500,0.075],["SD Xove",500,0.065],["Vilalba FS",600,0.06],["AD San Juan FS",650,0.085],["Antiguoko KE",500,0.065],["CD Pinseque",500,0.075],["CD Tafa FS",750,0.095],["Coras FS",400,0.055],["EMD Cadrete Forjas Casado",450,0.055],["Entrerríos Automatización (B)",430,0.07],["Ibararte FS",400,0.06],["Juv. del Círculo Católico",600,0.085],["Lauburu KE Ibarra",600,0.11],["Mondrate CD",550,0.06],["Otxartabe CD",700,0.085],["Rioja Sala",3800,0.075],["Sala Quinto CD Futsal",450,0.065],["Tauste FS",550,0.07],["Zierbena CDF",500,0.085],["AE Les Corts FS",600,0.085],["CCR Castelldefels",600,0.07],["CFS Ibi",800,0.075],["Canet FS",500,0.06],["Club Manresa FS",800,0.085],["Colegio El Pilar Valencia",500,0.075],["Hospitalet Bellsport",800,0.1],["Catgas B (Filial)",1500,0.095],["La Nucía FS",1000,0.075],["Llevant de Manacor FS",800,0.075],["Natació Sabadell",700,0.105],["Palma Futsal B (Filial)",3800,0.1],["Picassent FS",600,0.065],["Ripollet FS",700,0.08],["Sant Joan Despí CFS",500,0.065],["Ye Faky FS",650,0.075],["AD Alcorcón FS",1500,0.09],["Athletic Móstoles",400,0.06],["Bambatan Rena FS",400,0.055],["Bargas CD",500,0.07],["CD Albacete FS",800,0.095],["CD El Valle",400,0.075],["CD San Cristóbal Núñez",500,0.075],["CDU Loeches FS",450,0.06],["Ciudad de Torrejón",500,0.07],["Cobisa FS",500,0.075],["FS El Álamo",450,0.06],["FS Talavera",3000,0.13],["Grupo López Bolaños",550,0.08],["Inter JP Financial FS B (Filial)",800,0.1],["Sierra San Vicente FS",400,0.055],["Unión Tres Cantos",600,0.075],["Atlético Mengíbar FS",1000,0.135],["Blanca FS",500,0.06],["Bujalance FS",700,0.085],["CDB Salvatierra",400,0.06],["CFS Pinatar B (Filial)",500,0.065],["Crevillent FS",650,0.065],["Dos Hermanas FS",800,0.07],["Granada FS",700,0.085],["Imperio Los Rosales FS",500,0.07],["Jimbee Cartagena B (Filial)",4815,0.095],["Jumilla FS",800,0.08],["Malacitano Futsal",1200,0.09],["Moral FS (Filial/Vinc.)",500,0.085],["Nueva Era Melilla FS",600,0.095],["Sporting FS Almería",1000,0.075],["Virgili de Cádiz",1500,0.09],["AD Duggi Futsal",1500,0.065],["Aguas de Teror",600,0.065],["Agüimes FS",650,0.065],["Basilea FS",500,0.055],["CD Salesianos Tenerife",600,0.07],["CFS Chinguaro",600,0.065],["Cisneros Alter",600,0.065],["FS Bugedo",500,0.055],["Gran Canaria FS",5000,0.12],["Juv. Los Pinos",500,0.055],["La Salle San Ildefonso",500,0.06],["Las Cuevecitas FS",500,0.06],["Malta 97",600,0.075],["Matanza Tenerife FS",600,0.075],["Tenerife Iberia Toscal",1500,0.115]],"tercera":{"1":[["Arrels AE FS","Pavelló Municipal Congrés-Indians (Barcelona)",350,"#004c97","#ffffff",0.014],["CEFS Manlleu","Pavelló Municipal d'Esports de Manlleu",600,"#d50032","#ffffff",0.016],["CEFS Prosperitat","Poliesportiu Municipal La Prosperitat (Barcelona)",300,"#ffcd00","#101820",0.012],["CFS Arenys de Munt","Pavelló Municipal d'Arenys de Munt",500,"#00529f","#ffffff",0.015],["CFS La Unión Futsal","Poliesportiu Municipal Santa Coloma",400,"#d50032","#101820",0.014],["CN Caldes FS","Pavelló Bugarai (Caldes de Montbui)",500,"#0055a5","#ffffff",0.018],["Castellar FS","Pavelló Puigvert (Castellar del Vallès)",450,"#d50032","#ffffff",0.015],["EFS Palafolls","Palauet Municipal de Palafolls",600,"#00843d","#ffffff",0.014],["Escola Pia Sabadell","Pavelló Escola Pia Sabadell",500,"#ff6600","#101820",0.028],["Mataró B (Filial)","Pavelló Teresa Maria Roca (Mataró)",1000,"#d50032","#ffffff",0.025],["Montsant FS","Poliesportiu Municipal Montsant (Barcelona)",300,"#00843d","#ffffff",0.012],["Olímpic Floresta FS","Pavelló Municipal La Floresta (Sant Cugat)",400,"#d50032","#0033a0",0.016],["Racing Pineda","Pavelló Nino Buscató (Pineda de Mar)",600,"#d50032","#ffffff",0.015],["Rubí FS","Pavelló Municipal La Llana (Rubí)",500,"#d50032","#ffffff",0.018],["Sant Joan de Vilassar","Pavelló Paco Martín (Vilassar de Mar)",500,"#d50032","#ffffff",0.015],["Sant Quirze Vallès FS","Pavelló Municipal de Sant Quirze",450,"#00843d","#ffffff",0.015]],"2":[["Athletic Vilatorrada","Pavelló Municipal Sant Joan de Vilatorrada",450,"#004c97","#ffffff",0.014],["Atlètic La Seu d'Urgell","Palau d'Esports de La Seu d'Urgell",800,"#004c97","#ffffff",0.016],["Balaguer Comtat d'Urgell","Pavelló Poliesportiu Molí de l'Esquerrà",650,"#d50032","#ffffff",0.016],["CE Barri Riera","Poliesportiu Municipal Barri Riera (Cornellà)",350,"#004c97","#ffcd00",0.013],["ENFAF (Andorra)","Poliesportiu d'Andorra / Prat Gran",500,"#0033a0","#ffcd00",0.022],["Eixample Diferoptics","Poliesportiu Municipal Estació del Nord (BCN)",400,"#00529f","#ffffff",0.015],["Esparreguera CFS","Pavelló El Castell (Esparreguera)",500,"#d50032","#ffffff",0.015],["FS Castelldefels","Poliesportiu Can Roca (Castelldefels)",500,"#ffcd00","#0033a0",0.016],["FS Montbui","Pavelló Can Passanals (Santa Margarida)",400,"#00843d","#ffffff",0.013],["Frederic Mistral","Pavelló Escola Frederic Mistral (Barcelona)",300,"#004c97","#ffffff",0.012],["Futsal Lleida","Pavelló Municipal Juanjo Garra (Lleida)",600,"#004c97","#ffffff",0.02],["Guixes Fibra FS Solsona","Pavelló Municipal de Solsona",450,"#004c97","#ffffff",0.014],["Salou FS","Pavelló Municipal d'Esports de Salou",700,"#ffcd00","#0033a0",0.018],["Sant Sadurní","Pavelló Olímpic de l'Ateneu (Sant Sadurní)",800,"#d50032","#101820",0.016],["Tecnovit Alforja","Pavelló Poliesportiu d'Alforja",350,"#d50032","#ffffff",0.013],["Vilomara FS","Pavelló Municipal El Pont de Vilomara",350,"#00843d","#ffffff",0.012]],"3":[["AD Obispo Perelló","Polideportivo Colegio Obispo Perelló (Madrid)",400,"#004c97","#ffffff",0.015],["Aranjuez FS","Pabellón Agustín Marañón (Aranjuez)",600,"#d50032","#ffffff",0.016],["Arganda Futsal","Pabellón Virgen del Carmen (Arganda del Rey)",600,"#d50032","#101820",0.018],["Atl. Trabenco Zarzaquemada","Pabellón Olimpia (Leganés)",500,"#004c97","#ffffff",0.014],["CDE Andrés Segovia","Pabellón Carlos Ruiz (Leganés)",450,"#00843d","#ffffff",0.014],["CDE Casco Antiguo","CDM La Elipa (Madrid)",400,"#d50032","#ffffff",0.013],["Ciudad Villa de Vallecas","CDM Miguel Guillén Prim (Vallecas)",600,"#d50032","#ffffff",0.016],["Eurosiris","CDM Margot Moles (Vicálvaro, Madrid)",450,"#004c97","#ffcd00",0.014],["FS Diagonal","Polideportivo Municipal Dehesa Boyal (Sanse)",400,"#00529f","#ffffff",0.013],["Futsala Villaverde","CDM Plata y Castañar (Villaverde)",500,"#00843d","#ffffff",0.014],["La Villa Móstoles","Pabellón Municipal Villafontana (Móstoles)",400,"#004c97","#ffffff",0.014],["Pinar Alcorcón","Polideportivo Santo Domingo (Alcorcón)",500,"#ffcd00","#0033a0",0.015],["Rivas Futsal","Pabellón Cerro del Telégrafo (Rivas-Vaciamadrid)",850,"#d50032","#101820",0.03],["Simancas FS","CDM San Blas (Madrid)",450,"#004c97","#ffffff",0.014],["Sporting Las Águilas","CDM Aluche (Madrid)",600,"#00843d","#ffffff",0.014],["Sporting Morata","Pabellón Municipal de Morata de Tajuña",400,"#d50032","#ffffff",0.013]],"4":[["AA Pilaristas Flex Futsal","Polideportivo Colegio El Pilar (Madrid)",400,"#004c97","#ffffff",0.016],["AD Collado-Villalba","Pabellón Quique Blas (Collado Villalba)",700,"#ffcd00","#0033a0",0.018],["AD Escurialense","Polideportivo Navaarmado (El Escorial)",500,"#d50032","#ffffff",0.015],["Agustiniano","Polideportivo Colegio Agustiniano (Madrid)",400,"#d50032","#0033a0",0.015],["CD El Valle B (Filial)","Pabellón Colegio El Valle Sanchinarro (Madrid)",400,"#004b87","#ffcd00",0.024],["Ciudad de Torrejón B (Filial)","Pabellón Nuria Fernández (Torrejón de Ardoz)",500,"#004c97","#ffffff",0.022],["Dehesa Villalba","Pabellón Enrique Blas (Collado Villalba)",500,"#00843d","#ffffff",0.014],["Educa & Play","Polideportivo Municipal Dehesa Boyal (Sanse)",400,"#ff6600","#101820",0.013],["FS Chamberí","CDM Vallehermoso / Antonio Díaz Miguel (Madrid)",450,"#004c97","#ffffff",0.014],["FS San Fernando","Polideportivo Justo Gómez Salto (San Fernando)",550,"#ffffff","#101820",0.016],["Futsal Sanse","Pabellón Valvanera (San Sebastián de los Reyes)",500,"#d50032","#ffffff",0.016],["Lope de Vega","Polideportivo Lope de Vega (Alcalá de Henares)",400,"#004c97","#ffffff",0.014],["Parque Norte FS","CDM La Masó / Barrio del Pilar (Madrid)",400,"#00843d","#ffffff",0.013],["San Lorenzo Abantos","Polideportivo El Zaburdón (San Lorenzo Escorial)",500,"#004c97","#ffffff",0.014],["Spínola Chamartín","Polideportivo Colegio Sagrado Corazón (Madrid)",350,"#004c97","#ffffff",0.014],["Torrejón Sala Five-Play","Pabellón Jorge Garbajosa (Torrejón de Ardoz)",3136,"#004c97","#ffcd00",0.025]],"5":[["Alto Aller FS","Polideportivo Municipal de Caborana (Aller)",400,"#004c97","#ffffff",0.014],["Amigos Soto Barco","Polideportivo Municipal de Soto del Barco",400,"#d50032","#ffffff",0.013],["Arenas de Manzaneda","Polideportivo Municipal de Manzaneda (Oviedo)",350,"#00843d","#ffffff",0.013],["Avilés Sport","Complejo Deportivo Avilés / El Quirinal",800,"#00529f","#ffffff",0.018],["Concejo Valdés FS","Polideportivo Pedro Llera Losada (Luarca)",500,"#004c97","#ffffff",0.015],["Deportivo Laviana","Polideportivo Municipal de Pola de Laviana",500,"#d50032","#ffffff",0.015],["Gijón Playas","Pabellón de Deportes La Arena (Gijón)",700,"#d50032","#ffffff",0.02],["Infiesto FS Futsal","Polideportivo Municipal de Infiesto (Piloña)",400,"#00843d","#ffffff",0.013],["La Isla de Siero FS","Polideportivo Nuevo de Pola de Siero",600,"#ffcd00","#0033a0",0.016],["Lugones Rangers","Polideportivo Municipal de Lugones",450,"#004c97","#ffffff",0.014],["Rodiles FS","Polideportivo Manuel Busto (Villaviciosa)",500,"#d50032","#101820",0.02],["Rompiente FS","Polideportivo Municipal de Ribadesella",450,"#5bc2e7","#ffffff",0.014],["Salinas FS","Polideportivo Municipal de Salinas (Castrillón)",450,"#004c97","#ffffff",0.014],["San Cucao FS","Polideportivo Municipal de Llanera",450,"#00843d","#ffffff",0.014],["Santa Cruz FS","Polideportivo Municipal de Mieres",500,"#d50032","#ffffff",0.014],["Txamón Oviedo","Polideportivo Municipal Vallobín (Oviedo)",500,"#004c97","#ffffff",0.016]],"6":[["AF Antxo","Polideportivo Pasai Antxo (Pasaia)",400,"#d50032","#ffffff",0.014],["Aguraingo Oriamendi","Polideportivo Municipal de Agurain (Salvatierra)",450,"#00843d","#ffffff",0.014],["Albardero Rivabellosa","Polideportivo Municipal de Ribera Baja",350,"#d50032","#ffffff",0.013],["Aurrera de Vitoria FS","Polideportivo Olaranbe (Vitoria-Gasteiz)",450,"#d50032","#ffffff",0.016],["Beti Araba D13 Futsal","Polideportivo Ariznabarra (Vitoria-Gasteiz)",400,"#00843d","#d22630",0.014],["Donipari KE","Polideportivo Bidebieta (San Sebastián)",500,"#004c97","#ffffff",0.015],["Eskoriatza KE","Polideportivo Manuel Muñoz (Eskoriatza)",450,"#00843d","#ffffff",0.015],["Gernikako Lagunak","Polideportivo Santanape (Gernika)",500,"#ffffff","#101820",0.016],["Jarrilleros FS","Polideportivo Pando Aisia (Portugalete)",550,"#ffcd00","#101820",0.018],["Kukuyaga FS","Polideportivo Etxebarri (Etxebarri)",450,"#004c97","#ffffff",0.015],["Lauburu KE Ibarra B (Filial)","Polideportivo Belabieta (Ibarra)",600,"#662d91","#ffffff",0.022],["Mamarigako FS","Polideportivo Mikel Trueba (Santurtzi)",600,"#00843d","#ffffff",0.014],["Oiartzun KE","Polideportivo Elorsoro (Oiartzun)",500,"#004c97","#ffffff",0.015],["Santurtzi FS","Polideportivo Mikel Trueba (Santurtzi)",600,"#662d91","#ffffff",0.018],["Tolosala AFKE","Polideportivo Usabal (Tolosa)",650,"#004c97","#ffffff",0.018],["UFS Usansolo","Polideportivo Unkina (Usansolo / Galdakao)",450,"#d50032","#ffffff",0.014]],"7":[["AD San Juan FS B (Filial)","Polideportivo A.D. San Juan (Pamplona)",650,"#00843d","#ffffff",0.022],["Aralar Mendi","Polideportivo Municipal de Uharte Arakil",400,"#00843d","#ffffff",0.014],["Ardoi FS","Polideportivo Municipal de Zizur Mayor",550,"#004c97","#ffffff",0.016],["BF Taldea","Polideportivo Municipal de Barañáin",500,"#ffcd00","#101820",0.014],["CD Anaitasuna","Pabellón Anaitasuna (Pamplona)",2500,"#00843d","#ffffff",0.022],["CD Xota FS (Filial Osasuna Magna)","Pabellón Municipal Atakondoa (Irurtzun)",600,"#00843d","#d22630",0.028],["Cintruénigo FS","Pabellón Polideportivo de Cintruénigo",450,"#004c97","#ffffff",0.014],["Gazte Berriak Ansoáin","Polideportivo Idaki (Ansoáin)",500,"#00843d","#ffffff",0.015],["Ibararte B FS (Filial)","Polideportivo Zubiri (Esteribar)",400,"#00843d","#d22630",0.018],["Mendialdea KE","Polideportivo Municipal de Berriozar",500,"#00843d","#ffffff",0.014],["SD Alsasua","Polideportivo Zelandi (Alsasua)",500,"#d50032","#ffffff",0.015],["Universidad de Navarra FS","Polideportivo Universidad de Navarra (Pamplona)",600,"#d50032","#ffffff",0.018]],"8":[["AD FS Bueu","Pabellón Municipal Pablo Herbello (Bueu)",500,"#004c97","#ffffff",0.015],["Alto do Vento FS","Pabellón Municipal de Cambre",450,"#00843d","#ffffff",0.014],["Cidade de Narón","Pabellón Municipal A Gándara (Narón)",1000,"#004c97","#ffffff",0.028],["Concello de Begonte FS","Pabellón Municipal de Baamonde (Begonte)",400,"#004c97","#ffffff",0.015],["Gri Carballiño FS","Pabellón Paco Chao (O Carballiño)",600,"#00843d","#ffffff",0.016],["IES Coruxo","Pabellón Municipal de Coruxo (Vigo)",450,"#00843d","#ffffff",0.016],["Lugo Sala B (Filial)","Palacio Municipal de los Deportes (Lugo)",3500,"#d50032","#ffffff",0.024],["Marín Futsal","Pabellón Municipal A Raña (Marín)",800,"#004c97","#ffffff",0.02],["Os Meigallos FS","Pabellón Municipal de Sarria",550,"#d50032","#ffffff",0.015],["Outeiro de Rei","Pabellón Municipal de Outeiro de Rei",450,"#00843d","#ffffff",0.014],["Pazos de Borbén FS","Pabellón Municipal de Pazos de Borbén",450,"#d50032","#ffffff",0.018],["Pecheches FS","Pabellón Municipal de Poio / Pontevedra",400,"#ffcd00","#101820",0.013],["Poio FS","Pabellón Municipal A Seca (Poio)",600,"#d50032","#ffffff",0.016],["Redondela FS","Pabellón Municipal A Marisma (Redondela)",550,"#d50032","#ffffff",0.016],["Sala Ourense 2014","Pazo dos Deportes Paco Paz (Ourense)",5000,"#004c97","#ffffff",0.025],["Sport Sala Culleredo FS","Pabellón Municipal Tarrío (Culleredo)",500,"#d50032","#ffffff",0.015]],"9":[["Arcos de La Llana FS","Polideportivo Municipal de Arcos de la Llana",350,"#004c97","#ffffff",0.013],["CD Inter Sala","Pabellón Municipal de La Alamedilla (Salamanca)",600,"#004c97","#101820",0.018],["CD Ponfesala","Pabellón Municipal Lydia Valentín (Ponferrada)",1500,"#00529f","#ffffff",0.018],["CD Tres Columnas","Pabellón Municipal Conde de Foxá (Ciudad Rodrigo)",600,"#d50032","#ffffff",0.016],["FS Cuéllar Cojalba Futsal","Pabellón Municipal Santa Clara (Cuéllar)",650,"#00843d","#ffffff",0.02],["FS Salamanca B (Filial)","Pabellón Municipal de La Alamedilla (Salamanca)",600,"#d50032","#101820",0.022],["FS Valverde","Pabellón Municipal de Valverde del Majano",450,"#004c97","#ffffff",0.015],["La Bañeza FS","Pabellón Municipal de La Bañeza",600,"#662d91","#ffffff",0.016],["Racing Cuéllar","Pabellón Municipal Santa Clara (Cuéllar)",650,"#d50032","#101820",0.015],["River Zamora FS B (Filial)","Pabellón Municipal Ángel Nieto (Zamora)",1500,"#d50032","#ffffff",0.022],["Tierra Castellana","Pabellón Municipal de Arévalo (Ávila)",550,"#662d91","#ffffff",0.016],["Trepalio León Sala","Pabellón Municipal Camino de Santiago (Trobajo)",500,"#662d91","#ffffff",0.018],["Unión Arroyo FS","Polideportivo Antonio Garnacho (Arroyo Encomienda)",700,"#d50032","#ffffff",0.02],["Valladolid Sport Sala","Pabellón Lalo García (Valladolid)",800,"#662d91","#ffffff",0.02],["Villaquilambre FS","Polideportivo Municipal de Navatejera",450,"#00843d","#ffffff",0.014],["Zarzuela del Pinar","Pabellón Municipal de Zarzuela del Pinar",350,"#004c97","#ffffff",0.013]],"10":[["AFS Alcañiz","Polideportivo Municipal de Alcañiz",650,"#004c97","#ffffff",0.016],["Ainzón FS","Pabellón Polideportivo de Ainzón",350,"#d50032","#ffffff",0.012],["Boca Híjar","Pabellón Municipal de Híjar",400,"#004c97","#ffcd00",0.014],["Borja FS","Pabellón Polideportivo de Borja",450,"#004c97","#ffffff",0.014],["CD Muel FS","Pabellón Municipal de Muel",350,"#00843d","#ffffff",0.013],["CD Paniza FS","Pabellón Municipal de Paniza",350,"#d50032","#ffffff",0.012],["Daroca FS","Pabellón Polideportivo de Daroca",400,"#d50032","#ffcd00",0.013],["El Burgo FS","Pabellón Municipal de El Burgo de Ebro",400,"#004c97","#ffffff",0.014],["Exea FS","Polideportivo Municipal de Ejea de los Caballeros",650,"#004c97","#ffffff",0.016],["FS Caspe","Pabellón Polideportivo Municipal de Caspe",500,"#ffcd00","#0033a0",0.015],["La Unión Calatayud","Pabellón Polideportivo de Calatayud",650,"#d50032","#ffffff",0.016],["Mancomunidad Altiplano","Pabellón Municipal de Alfamén / Cariñena",400,"#00843d","#ffffff",0.013],["Pirineos Sagrado Corazón","Pabellón Colegio Sagrado Corazón (Zaragoza)",400,"#004c97","#ffffff",0.015],["Utebo FS","Palacio de los Deportes de Utebo",800,"#004c97","#ffffff",0.018],["Wanapix Sala 10 B (Filial)","Pabellón Siglo XXI (Zaragoza)",2780,"#ffffff","#0033a0",0.03],["Zafán FS","Pabellón Municipal de La Puebla de Híjar",400,"#d50032","#101820",0.014]],"11":[["CFS Gotiagua","Pabellón Municipal de Arucas",500,"#004c97","#ffffff",0.015],["Cruce de Arinaga","Pabellón Municipal Cruce de Arinaga (Agüimes)",550,"#00843d","#ffffff",0.016],["Gran Canaria B (Filial)","Centro Insular de Deportes (Las Palmas)",5000,"#ffcd00","#0033a0",0.026],["Interisleta GC","Pabellón La Isleta / Pepe Armas (Las Palmas)",500,"#004c97","#ffcd00",0.015],["Los Alares FS","Pabellón Municipal de Telde / Paco Artiles",800,"#d50032","#ffffff",0.015],["MaspaSala","Pabellón Municipal de San Fernando (Maspalomas)",650,"#00529f","#ffffff",0.018],["Santidad Banot","Pabellón Municipal de Santidad (Arucas)",450,"#d50032","#ffffff",0.014],["Tiñosa ADCR","Pabellón Municipal de Tías (Lanzarote)",600,"#004c97","#ffffff",0.018],["Trican Lanzarote FS","Pabellón Ciudad Deportiva Lanzarote (Arrecife)",800,"#d50032","#0033a0",0.018],["UD San Nicolás FS","Pabellón Municipal de La Aldea de San Nicolás",450,"#004c97","#ffffff",0.015],["Valsefutsal","Pabellón Municipal de Valsequillo",450,"#00843d","#ffffff",0.014]],"12":[["AD Costa Tenerife","Pabellón Municipal de Arona / Los Cristianos",600,"#00529f","#ffffff",0.016],["Adeje 78","Pabellón Las Torres (Adeje)",650,"#d50032","#ffffff",0.016],["Bohemios FS","Pabellón Municipal Paco Álvarez (S/C Tenerife)",500,"#ffffff","#101820",0.015],["CD Tijartava Tazacorte","Pabellón Municipal de Tazacorte (La Palma)",450,"#004c97","#ffffff",0.016],["CFS Costa Sur","Pabellón Municipal de Granadilla de Abona",550,"#004c97","#ffcd00",0.016],["China Igueste FS","Pabellón Municipal de Igueste de Candelaria",400,"#d50032","#ffffff",0.014],["FS La Victoria","Pabellón Municipal de La Victoria de Acentejo",500,"#00843d","#ffffff",0.015],["Las Cuevecitas B (Filial)","Pabellón Municipal de Candelaria",500,"#d50032","#ffffff",0.02],["Matanza Tenerife B FS (Filial)","Pabellón Municipal de La Matanza",500,"#00843d","#ffffff",0.02],["Maxola Laguna","Pabellón Juan Ríos Tejera (La Laguna)",1500,"#662d91","#ffffff",0.018],["Mensajero FS","Pabellón Roberto Rodríguez Estrello (S/C La Palma)",800,"#d50032","#101820",0.018],["Ronda Puerto Cruz","Pabellón Miguel Ángel Díaz Molina (Puerto Cruz)",650,"#004c97","#ffffff",0.016],["Sala Gomera","Pabellón Audillón (San Sebastián de La Gomera)",550,"#004c97","#ffffff",0.016],["Sprinters FS","Pabellón Municipal de El Rosario / Esperanza",450,"#ff6600","#101820",0.014],["UD Norte","Pabellón Municipal de Barlovento (La Palma)",400,"#00843d","#ffffff",0.015]],"13":[["AD Albatros Yecla","Pabellón José Ortega Chumilla (Yecla)",800,"#004c97","#ffffff",0.016],["AD Alhama FS","Pabellón Adolfo Suárez (Alhama de Murcia)",600,"#004c97","#ffffff",0.016],["Águilas FC","Pabellón Agustín Muñoz (Águilas)",650,"#004c97","#ffffff",0.018],["CD Archivel FS","Pabellón Municipal de Archivel (Caravaca)",350,"#d50032","#ffffff",0.013],["CD Campos","Pabellón Municipal de Campos del Río",400,"#00843d","#ffffff",0.014],["CD El Palmar FS","Pabellón Municipal de El Palmar (Murcia)",500,"#00843d","#ffffff",0.016],["CFS Capuchinos","Pabellón Municipal de Totana / Manolo Ibáñez",600,"#8b4513","#ffffff",0.016],["Cieza FS","Pabellón Juan José Angosto (Cieza)",700,"#d50032","#ffffff",0.018],["El Niño de Mula","Pabellón Municipal Javi López (Mula)",500,"#004c97","#ffffff",0.015],["El Puntarrón FS","Pabellón Municipal de Mula / El Puntarrón",400,"#ffcd00","#101820",0.014],["FS Librilla","Pabellón Municipal de Librilla",450,"#d50032","#ffffff",0.014],["FS Sangonera La Verde","Pabellón Municipal de Sangonera la Verde",450,"#00843d","#ffffff",0.015],["Futsal Mazarrón","Pabellón Municipal La Aceña (Mazarrón)",650,"#d50032","#0033a0",0.018],["PR7 Murcia FS","Pabellón Príncipe de Asturias (Murcia)",3000,"#d50032","#101820",0.018],["Patrulla Águila San Javier","Pabellón Príncipe Felipe (San Javier)",700,"#004c97","#ffcd00",0.018],["Torre Pacheco FS","Pabellón Virgen del Pasico (Torre-Pacheco)",700,"#004c97","#ffffff",0.016]],"14":[["Albereda de Castellón FS","Pabellón Ciutat de Castelló / Chencho",600,"#00843d","#ffffff",0.015],["Alboraya FS","Pabellón Municipal Ciutat de l'Esport (Alboraya)",600,"#d50032","#ffffff",0.016],["Bisontes Castellón FS","Pabellón Ciutat de Castelló (Castellón)",4500,"#004c97","#ffffff",0.03],["CD Corbera FS","Pabellón Municipal de Corbera",400,"#d50032","#ffffff",0.014],["CD Santa Ana","Polideportivo Municipal Nazaret (Valencia)",450,"#004c97","#ffffff",0.014],["CFS Atl. Moncadense","Pabellón Municipal Sara Moreno (Moncada)",550,"#d50032","#ffffff",0.016],["CFS Navarti","Pabellón Municipal de Onda / Víctor Cabedo",700,"#004c97","#ffcd00",0.016],["CFS Riba-Roja","Pabellón Municipal de Riba-roja de Túria",600,"#d50032","#ffffff",0.016],["Castillo de Requena","Pabellón Municipal de Requena",550,"#d50032","#ffffff",0.015],["L'Olleria Club d'Albaida","Pabellón Municipal La Solana (L'Olleria)",500,"#d50032","#0033a0",0.015],["Maristas Cullera","Pabellón Municipal de Cullera",600,"#004c97","#ffffff",0.015],["Maristas Valencia","Polideportivo Colegio Maristas (Valencia)",450,"#004c97","#ffffff",0.016],["Mislata FS","Pabellón El Quint (Mislata)",650,"#d50032","#ffffff",0.016],["Peñíscola FS B (Filial)","Pabellón Municipal Juan Vizcarro (Peñíscola)",1050,"#002d72","#ffffff",0.028],["Puçol FS","Palacio Municipal de Deportes de Puçol",600,"#d50032","#ffffff",0.015],["Segorbe FS","Pabellón Polideportivo Municipal de Segorbe",650,"#ffcd00","#0033a0",0.018],["Tavernes Blanques","Pabellón Municipal de Tavernes Blanques",450,"#00843d","#ffffff",0.014]],"15":[["Busot FS","Pabellón Municipal de Busot",350,"#004c97","#ffffff",0.013],["CFS Horadada","Pabellón Municipal Pilar de la Horadada",600,"#004c97","#ffffff",0.016],["Calpe FS","Pabellón Municipal Domingo Crespo (Calpe)",650,"#004c97","#ffffff",0.016],["Castalla FS","Pabellón Municipal de Castalla",500,"#d50032","#ffffff",0.015],["Club Cerramientos Abatibles","Pabellón Municipal de Elche / Toscar",500,"#00843d","#ffffff",0.016],["Elche 2012","Pabellón Esperanza Lag (Elche)",2000,"#00843d","#ffffff",0.022],["FS Callosa","Pabellón Municipal de Callosa de Segura",500,"#d50032","#ffffff",0.015],["L'Alfàs del Pi FS","Pabellón Pau Gasol (L'Alfàs del Pi)",700,"#004c97","#ffffff",0.016],["Novelda CF","Pabellón Municipal La Magdalena (Novelda)",600,"#00843d","#ffffff",0.015],["Nueva Elda FS","Pabellón Ciudad de Elda / Florentino Ibáñez",1500,"#004c97","#ffffff",0.022],["Orihuela FS","Pabellón Bernardo Ruiz (Orihuela)",700,"#ffcd00","#0033a0",0.016],["Petrer FS","Pabellón Gedeón e Isaías Guardiola (Petrer)",700,"#d50032","#ffffff",0.016],["RC Dinamita-Albatera","Pabellón Santiago Sanz (Albatera)",500,"#d50032","#101820",0.015],["San Vicente-Hércules FS","Pabellón Ginés Alenda (San Vicente Raspeig)",800,"#004c97","#ffffff",0.02],["Serelles Alcoy","Polideportivo Francisco Laporta (Alcoy)",800,"#004c97","#ffffff",0.016]],"16":[["CD Horche FS","Pabellón Municipal de Horche (Guadalajara)",400,"#004c97","#ffffff",0.014],["CD Toledo FS","Pabellón Javier Lozano Cid (Toledo)",1200,"#00843d","#ffffff",0.022],["CFS Minaya","Pabellón Municipal de Minaya (Albacete)",400,"#d50032","#ffffff",0.014],["Ciudad de Guadalajara","Palacio Multiusos de Guadalajara",5800,"#662d91","#ffffff",0.022],["Daimiel FS","Pabellón Municipal de Daimiel (Ciudad Real)",650,"#ffffff","#101820",0.016],["EMD Sacedón","Pabellón Municipal de Sacedón (Guadalajara)",400,"#004c97","#ffffff",0.014],["Euroarmavi Villacañas","Pabellón Las Pirámides (Villacañas)",550,"#d50032","#ffffff",0.016],["FS Menasalbas","Pabellón Municipal de Menasalbas (Toledo)",400,"#00843d","#ffffff",0.014],["FS Olías del Rey","Pabellón Municipal de Olías del Rey (Toledo)",450,"#004c97","#ffffff",0.015],["FS Santa Cruz","Pabellón Municipal de Santa Cruz de Mudela",450,"#d50032","#ffffff",0.015],["FS Vivocuenca","Polideportivo El Sargal (Cuenca)",1500,"#d50032","#101820",0.022],["Futsal Villarrobledo","Pabellón Pintores (Villarrobledo)",700,"#d50032","#ffffff",0.018],["Infantes FS","Pabellón Municipal de Villanueva de los Infantes",500,"#004c97","#ffffff",0.015],["La Celestina","Pabellón Municipal de La Puebla de Montalbán",450,"#004c97","#ffffff",0.014],["UDAF Albacete","Pabellón Lepanto (Albacete)",600,"#ffffff","#101820",0.018],["Viña Albali Valdepeñas B (Filial)","Pabellón Virgen de la Cabeza (Valdepeñas)",2000,"#004b87","#ffffff",0.03]],"17":[["Alcalá de Guadaíra FS","Pabellón Plácido Fernández Viagas (Alcalá)",600,"#004c97","#ffffff",0.018],["Apaga y Vámonos","Pabellón Municipal de Doña Mencía (Córdoba)",450,"#d50032","#ffffff",0.015],["CD Benalup FS","Pabellón Municipal Joselito (Benalup-Casas Viejas)",450,"#00843d","#ffffff",0.014],["CD Deporte y Ocio","Pabellón Municipal de San Juan de Aznalfarache",450,"#004c97","#ffffff",0.014],["CD Olímpic de Triana FS","Centro Deportivo Paraguas (Sevilla)",400,"#00843d","#ffffff",0.015],["CD Villalba FS","Pabellón Municipal de Villalba del Alcor (Huelva)",400,"#d50032","#ffffff",0.014],["Círc. Mercantil e Industria","Instalaciones Círculo Mercantil (Sevilla)",400,"#004c97","#ffffff",0.016],["Cádiz Futsal","Complejo Deportivo Ciudad de Cádiz",1500,"#ffcd00","#0033a0",0.018],["Córdoba Patrimonio B (Filial)","Palacio Municipal Vista Alegre (Córdoba)",3500,"#ffffff","#008b45",0.026],["Decorséneca CD","IDM Valdeolleros / Fátima (Córdoba)",450,"#00843d","#ffffff",0.016],["Hamar CD","Pabellón Municipal de Chiclana / Ciudad Chiclana",600,"#004c97","#ffffff",0.015],["Isleño FS","Pabellón Municipal Bahía Sur (San Fernando)",1200,"#004c97","#ffffff",0.018],["La Palma FS","Pabellón Municipal de La Palma del Condado",550,"#d50032","#ffffff",0.016],["Santaella 2010 FS","Pabellón Municipal Felipe Reyes (Santaella)",450,"#004c97","#ffffff",0.014],["UD Alchoyano FS","Pabellón Pico del Campo (Alcalá de los Gazules)",400,"#00843d","#ffffff",0.014],["UD Los Amigos","Pabellón Municipal de Los Barrios / Algeciras",500,"#d50032","#ffffff",0.014]],"18":[["AV El Torcal FS","Pabellón El Torcal (Málaga)",400,"#5bc2e7","#ffffff",0.014],["Albolote FS","Pabellón Municipal de Albolote (Granada)",550,"#d50032","#ffffff",0.016],["Algarinejo 2012 FS","Pabellón Municipal de Algarinejo (Granada)",350,"#004c97","#ffffff",0.013],["At. Torre del Mar FS","Pabellón Maestro Salvador Sánchez (Torre del Mar)",500,"#004c97","#ffffff",0.015],["Avanza Jaén FS B (Filial)","Pabellón Municipal de La Salobreja (Jaén)",1400,"#ffcd00","#0033a0",0.024],["Boca Juniors FS Priego","Pabellón Rafa López (Priego de Córdoba)",550,"#0033a0","#ffcd00",0.015],["CD Vícar","Pabellón Municipal José Cano (Vícar, Almería)",650,"#d50032","#ffffff",0.016],["Chirivel FS","Pabellón Municipal de Chirivel (Almería)",350,"#00843d","#ffffff",0.013],["Dama de Baza BM","Pabellón Municipal de Baza (Granada)",600,"#d50032","#ffffff",0.015],["Futsal Archidona","Pabellón Fernando Rodríguez (Archidona, Málaga)",500,"#d50032","#ffffff",0.015],["Gamarra FS","Pabellón Colegio Gamarra (Málaga)",400,"#004c97","#ffffff",0.015],["Granada FS B (Filial)","Complejo Deportivo Núñez Blanca (Granada)",700,"#d50032","#ffffff",0.022],["Mancha Real FS","Pabellón Municipal de Mancha Real (Jaén)",500,"#00843d","#ffffff",0.015],["Poli Ejido FS","Pabellón Municipal de El Ejido (Almería)",2000,"#5bc2e7","#ffffff",0.018],["Torremolinos FS","Palacio San Miguel (Torremolinos)",1200,"#00843d","#ffffff",0.016],["UD Coineña FS","Polideportivo Municipal del Rodeo (Coín, Málaga)",650,"#d50032","#ffffff",0.02]],"19":[["AE Manacor B (Filial)","Pavelló Miquel Àngel Nadal (Manacor)",800,"#d50032","#ffffff",0.022],["Alaró FS","Poliesportiu Municipal d'Alaró",400,"#004c97","#ffffff",0.014],["Alcúdia Futsal","Pavelló Municipal d'Alcúdia",550,"#00843d","#ffffff",0.016],["CFS Joves d'Inca","Palau Municipal d'Esports d'Inca",800,"#d50032","#101820",0.016],["CFS Montesión","Pavelló Col·legi Montesión (Palma)",450,"#004c97","#ffffff",0.016],["CSE Juan de Ávila","Poliesportiu Son Moix / Palmanova (Palma)",400,"#004c97","#ffcd00",0.014],["ETB Calvià","Pavelló Galatzó (Calvià)",700,"#ff6600","#101820",0.02],["Ibiza FS","Polideportivo Es Pratet (Ibiza)",600,"#5bc2e7","#ffffff",0.018],["Inter Campos FS","Pavelló Municipal de Campos",450,"#d50032","#ffffff",0.014],["Muro FS","Poliesportiu Municipal de Muro",450,"#004c97","#ffffff",0.014],["Racing Andratx FS","Palau Municipal d'Esports d'Andratx",500,"#004c97","#ffffff",0.015],["Sant Joan CE","Poliesportiu Municipal de Sant Joan",350,"#d50032","#ffffff",0.013],["Son Ferrer Futsal","Pavelló Son Ferrer (Calvià)",450,"#00843d","#ffffff",0.015],["Son Oliva FS","Poliesportiu Son Oliva (Palma)",400,"#004c97","#ffffff",0.014],["Urbanitzacions Grupo Osa","Pavelló Municipal de Llucmajor",500,"#ffcd00","#101820",0.016]],"20":[["AD Baños Futsal","Polideportivo Municipal de Baños de Río Tobía",400,"#d50032","#ffffff",0.014],["AD Quel","Polideportivo Municipal de Quel",350,"#004c97","#ffffff",0.013],["Aldea FS","Polideportivo Municipal de Aldeanueva de Ebro",400,"#00843d","#ffffff",0.014],["Camino Cienta","Polideportivo Lobete (Logroño)",600,"#d50032","#ffffff",0.015],["Cosmos FS","Polideportivo Gonzalo de Berceo (Logroño)",450,"#004c97","#ffffff",0.014],["FS Albelda","Polideportivo Albaida (Albelda de Iregua)",450,"#d50032","#ffffff",0.015],["Graccurris FS","Polideportivo La Molineta (Alfaro)",600,"#d50032","#ffffff",0.016],["Nalda FS","Polideportivo Municipal de Nalda",350,"#00843d","#ffffff",0.013],["Rápid de Murillo","Polideportivo Municipal de Murillo de Río Leza",400,"#d50032","#ffffff",0.014],["Sorzano FS","Polideportivo Municipal de Sorzano",300,"#004c97","#ffffff",0.012],["Soto Sala","Polideportivo Municipal de Soto en Cameros",300,"#00843d","#ffffff",0.012],["Villa de Entrena","Polideportivo Municipal de Entrena",400,"#004c97","#ffffff",0.014],["Villa de Ribafrecha","Polideportivo Municipal de Ribafrecha",400,"#d50032","#ffffff",0.014],["Villamediana FS","Polideportivo Municipal de Villamediana",450,"#004c97","#ffffff",0.015],["Yagüe FS","Polideportivo Yagüe (Logroño)",400,"#ffcd00","#101820",0.014]],"21":[["AD Muriedas-Urrutia","Pabellón Municipal Pedro Velarde (Muriedas)",600,"#004c97","#ffffff",0.016],["AD San Miguel Cobo-Lely","Pabellón Municipal de Meruelo",450,"#00843d","#ffffff",0.015],["Aislamientos San Felices","Pabellón Municipal de San Felices de Buelna",400,"#d50032","#ffffff",0.014],["Castro Urdiales FS","Pabellón Peru Zaballa (Castro-Urdiales)",800,"#d50032","#ffffff",0.018],["El Minchón","Pabellón Municipal de Guarnizo / Astillero",500,"#00843d","#ffffff",0.014],["FS Sámano","Polideportivo Municipal de Sámano (Castro)",400,"#ffcd00","#101820",0.014],["Herrera Moderno","Pabellón La Cantábrica (El Astillero)",600,"#004c97","#ffffff",0.015],["La Folía FS","Pabellón Municipal de San Vicente de la Barquera",450,"#004c97","#ffffff",0.014],["Montecio FS","Pabellón Municipal de Monte (Santander)",400,"#00843d","#ffffff",0.014]],"23":[["AD Casar de Cáceres","Pabellón Municipal de Casar de Cáceres",450,"#00843d","#ffffff",0.014],["AD El Cruce Torrecillas FS","Pabellón Municipal de Torrecillas de la Tiesa",350,"#d50032","#ffffff",0.013],["AD Granja FS","Pabellón Municipal de Granja de Torrehermosa",400,"#004c97","#ffffff",0.014],["AD Madroñera","Pabellón Municipal de Madroñera",400,"#00843d","#ffffff",0.014],["Albroksa FS","Pabellón Teodoro Casado (Cáceres)",500,"#004c97","#ffcd00",0.016],["Arroyo FS","Pabellón Municipal de Arroyo de la Luz",500,"#004c97","#ffffff",0.015],["Burguillos del Cerro","Pabellón Municipal de Burguillos del Cerro",400,"#d50032","#ffffff",0.014],["CD Alfar Salvatierra","Pabellón Municipal de Salvatierra de los Barros",400,"#00843d","#ffffff",0.015],["Cáceres Universidad","Pabellón V Centenario / Universidad (Cáceres)",600,"#00843d","#101820",0.018],["Ciudad Villanueva Fresno","Pabellón Municipal de Villanueva del Fresno",400,"#d50032","#ffffff",0.014],["Ciudad de Almendralejo","Pabellón San Roque (Almendralejo)",650,"#004c97","#ffffff",0.016],["Colegio San José","Pabellón Colegio San José (Villafranca Barros)",500,"#004c97","#ffffff",0.016],["EF Jarandilla","Pabellón Municipal de Jarandilla de la Vera",400,"#00843d","#ffffff",0.014],["EF Talayuela","Pabellón Municipal de Talayuela",500,"#00843d","#ffffff",0.015],["Jerez Futsal","Pabellón Francisco José Rivera (Jerez Caballeros)",600,"#00843d","#101820",0.018],["Navalmoral FS","Pabellón Municipal Antonio Jara (Navalmoral)",650,"#00843d","#ffffff",0.018]],"24":[["Atlético Melilla FS","Pabellón Lázaro Fernández (Melilla)",500,"#d50032","#ffffff",0.016],["Boomerang Melilla","Pabellón Guillermo García Pezzi (Melilla)",600,"#004c97","#ffffff",0.015],["Club Atlético Mediterráneo","Pabellón Lázaro Fernández (Melilla)",500,"#004c97","#ffcd00",0.015],["Hermandad Melillense","Pabellón Guillermo García Pezzi (Melilla)",600,"#00843d","#ffffff",0.015],["Imperio Melilla FS","Pabellón Lázaro Fernández (Melilla)",500,"#d50032","#101820",0.015],["Melistar Futsal B (Filial)","Pabellón Javier Imbroda Ortiz (Melilla)",2900,"#00529f","#ffcd00",0.024],["Nueva Era Melilla FS B (Filial)","Pabellón Guillermo García Pezzi (Melilla)",600,"#004c97","#ffcd00",0.02]]}}''')
AFORO_B = iter(CATEGORIAS['segunda_b'])
# Tercera División: grupo -> [nombre, pista, aforo, color1, color2, presupuesto en millones]
def _clave(s):
    s = unicodedata.normalize('NFD', re.sub(r'\(.*?\)', '', s)).lower()
    s = re.sub(r' (fs|ke|melilla)\s*$', '', s.strip())
    return re.sub(r'[^a-z0-9]', '', s).replace('eurosiris', 'eurosisis').replace('talayuela', 'tarayuela')
TERCERA = {(int(g), _clave(r[0])): r for g, filas_g in CATEGORIAS['tercera'].items() for r in filas_g}
bajas = []
for nombre_div, lista in leer_divisiones():
    base = 'Segunda División B' if nombre_div.startswith('Segunda División B') else nombre_div.split(' - ')[0]
    lo, hi = NIVEL.get(base, (50, 57))
    filas = []
    for nombre in lista:
        h = zlib.crc32(nombre.encode('utf-8'))
        c1, c2 = PALETA[h % len(PALETA)]
        val = lo + (h >> 5) % max(1, hi - lo + 1)
        fila={'id': _slug(nombre), 'nombre': nombre, 'nombre_corto': nombre,
                      'corto': ''.join(w[0] for w in nombre.replace('-', ' ').split()[:3]).upper(),
                      'c1': c1, 'c2': c2, 'valoracion': val, 'puntos': 0,
                      'logo': DIV_LOGOS.get(nombre),
                      'jugadores': [], 'palmares': {}}
        if nombre == 'Acció Sant Martí Assoc CC':
            fila['jugadores'] = reales(PLANTILLAS['accio-sant-marti'])
        if nombre == 'Catgas B':
            fila['jugadores'] = reales(PLANTILLAS['catgas-b'])
        if nombre == 'Sant Quirze Vallès FS':
            _jug = reales(PLANTILLAS['sant-quirze'])
            for _j in _jug:
                _av = AVATARES.get(_j['nombre'])
                if _av:
                    _a = dict(_av); _a['c1'] = c1; _a['c2'] = None; _a['mood'] = 'normal'
                    _j['avatar'] = _a
            fila['jugadores'] = _jug
            fila['equipaciones'] = {
                'primera': {'s': '#0d5c3a', 't': '#d81f2a', 'sh': '#0d5c3a', 'so': '#0d5c3a', 'pat': 'sqf1'},
                'segunda': {'s': '#f2f2f2', 't': '#d81f2a', 'sh': '#151516', 'so': '#ffffff', 'pat': 'sqf2'},
                'portero': ['#ffd400', '#5bc2e7']}
        if nombre in FILIALES:
            padre = next((c['id'] for c in clubes if c['nombre'] == FILIALES[nombre] or c['nombre_corto'] == FILIALES[nombre]), _slug(FILIALES[nombre]))
            fila['esFilialDe'] = padre
        if base == 'Segunda División':
            pista, ciudad, aforo, c1, c2, mn, mx = SEGUNDA[nombre]
            fila.update({'estadio': pista, 'ciudad': ciudad, 'aforo': aforo, 'c1': c1, 'c2': c2,
                         'presupuesto': round((mn + mx) / 2, 3), 'presupuesto_rango': [mn, mx]})
        if base == 'Segunda División B':
            ini, pista, ciudad, c1, c2 = next(SEGUNDA_B).split('|')
            assert nombre.startswith(ini), (nombre, ini)
            fila_b = next(AFORO_B)
            assert fila_b[0].startswith(ini), (fila_b[0], ini)
            fila.update({'estadio': pista, 'ciudad': ciudad, 'c1': '#' + c1.lower(), 'c2': '#' + c2.lower(),
                         'aforo': fila_b[1], 'presupuesto': fila_b[2]})
        if base == 'Tercera División':
            _, pista, aforo, c1, c2, pr = TERCERA.pop((int(nombre_div.split()[-1]), _clave(nombre)))
            ciudad = re.search(r'\(([^()]*)\)\s*$', pista)
            fila.update({'estadio': pista[:ciudad.start()].strip() if ciudad else pista, 'aforo': aforo,
                         'c1': c1, 'c2': c2, 'presupuesto': pr})
            if ciudad: fila['ciudad'] = ciudad[1]
            if int(nombre_div.split()[-1]) in (1, 2): fila['region'] = 'CAT'  # Tercera catalana: puede descender a la División de Honor
        if base == 'División de Honor Catalana':
            _, pista, ciudad, aforo, c1, c2 = DH_CAT[int(nombre_div.split()[-1])][nombre]
            fila.update({'estadio': pista, 'ciudad': ciudad, 'aforo': int(aforo), 'c1': '#' + c1.lower(), 'c2': '#' + c2.lower(),
                         'presupuesto': round(0.012 + (int(aforo) - 300) * 0.00002, 3), 'region': 'CAT'})
            if nombre == 'Acció Sant Martí Assoc CC': fila['presupuesto'] = 0.018
            if nombre == 'Acció Sant Martí Assoc CC':
                # cantera personalizada: salen primero, en este orden (después, aleatorios)
                fila['canteranos'] = [dict(nombre=n, posiciones=[p], pos={'POR': 'GK', 'CIE': 'DF', 'PIV': 'FW'}.get(p, 'MF'), nac=na, nacido=an, pie=pie, gr=gr, potencial=62,
                    atributos=({k: gr for k in ('REF', 'COL', 'MAN', 'SAL', 'SAQ', 'PIE')} if p == 'POR' else {k: gr for k in ('RIT', 'TIR', 'PAS', 'REG', 'DEF', 'FÍS')}))
                    for n, p, an, na, pie, gr in [('Álvaro', 'ALA', 2012, 'ES', 'D', 38), ('Axel Martín', 'ALA', 2012, 'ES', 'I', 38), ('Denis de Arostegui', 'ALA', 2011, 'ES', 'D', 42),
                    ('Enzo Labajos', 'CIE', 2011, 'ES', 'D', 42), ('Lautaro Lovage', 'PIV', 2011, 'AR', 'D', 42), ('Leo Rodríguez', 'ALA', 2011, 'ES', 'D', 42),
                    ('Martí Guasch', 'ALA', 2011, 'ES', 'D', 42), ('Nil Franco', 'CIE', 2011, 'ES', 'D', 42), ('Pablo Rodríguez', 'POR', 2012, 'ES', 'D', 38)]]
        filas.append(fila)
    idx = len(bajas)
    for f in filas:
        if idx == 0:
            f['zona'] = ZONA_P.get(f['nombre'], 3)
        elif idx <= 6:
            f['zona'] = ZONA_2B[idx-1]
        else:
            f['zona'] = ZONA_3A[min(len(ZONA_3A)-1, idx-7)]
        if f.get('region') == 'CAT': f['zona'] = 2
    bajas.append({'nombre': nombre_div, 'clubes': filas, 'reglas': None, 'logo': LOGO_DIV.get(base)})
assert not TERCERA, list(TERCERA)[:5]
print(sum(len(d['clubes']) for d in bajas), 'clubes en divisiones inferiores,', sum(1 for d in bajas for c in d['clubes'] if c.get('logo')), 'con logo')

# Portugal: Liga Placard (plantillas autogeneradas por el juego)
SOFA = 'https://img.sofascore.com/api/v1/team/%d/image'
PT_CLUBES = [  # id, nombre, estadio, ciudad, aforo, color1, color2, presupuesto (M), GRL, sofascore
 ('sporting','Sporting CP','Pavilhão João Rocha','Lisboa',3000,'#00843D','#FFFFFF',3.2,89,26270),
 ('benfica','SL Benfica','Pavilhão Fidelidade','Lisboa',2400,'#D50032','#FFFFFF',3.0,88,26259),
 ('braga','SC Braga','Arena Braga','Braga',1500,'#D50032','#FFFFFF',1.5,84,54239),
 ('leoes','Leões Porto Salvo','Pavilhão dos Leões de Porto Salvo','Oeiras',700,'#004C97','#FFCD00',.9,81,54247),
 ('fundao','AD Fundão','Pavilhão Municipal do Fundão','Fundão',1050,'#004C97','#FFFFFF',.65,79,26256),
 ('electrico','Eléctrico FC','Pavilhão Gimnodesportivo de Ponte de Sor','Ponte de Sor',700,'#FFCD00','#101820',.6,79,298130),
 ('zezere','SC Ferreira do Zêzere','Pavilhão Municipal de Ferreira do Zêzere','Ferreira do Zêzere',600,'#00843D','#FFFFFF',.5,77,398982),
 ('portimonense','Portimonense SC','Pavilhão Gimnodesportivo de Portimão','Portimão',1000,'#FFFFFF','#101820',.45,76,327839),
 ('rioave','Rio Ave FC','Pavilhão de Desportos de Vila do Conde','Vila do Conde',800,'#00843D','#FFFFFF',.45,76,44125),
 ('vendanova','UP Venda Nova','Pavilhão Municipal da Venda Nova','Amadora',500,'#004C97','#FFFFFF',.35,74,394867),
 ('famalicao','FC Famalicão','Pavilhão Municipal de Vila Nova de Famalicão','Famalicão',1000,'#004C97','#FFFFFF',.35,74,1115731),
 ('torreense','SCU Torreense','Pavilhão Física Torres Vedras','Torres Vedras',800,'#004C97','#D50032',.35,74,394054)]
PT_PAL = {'sporting': {'league':19,'cup':10,'lc':6,'sc':12,'ucl':2}, 'benfica': {'league':8,'cup':8,'lc':4,'sc':9,'ucl':1},
          'fundao': {'cup':1}, 'braga': {'cup':1,'sc':1}}
PORTUGAL = {'nombre': 'Portugal', 'codigo': 'PT', 'historicos': [
  {'nombre': 'AR Freixieiro', 'logo': SOFA % 26257, 'palmares': {'league': 1}},
  {'nombre': 'Instituto D. João V', 'logo': SOFA % 26264, 'palmares': {'league': 1}}],
  'competiciones': [{'clave':'league','nombre':'Liga Placard'},{'clave':'cup','nombre':'Taça de Portugal de Futsal'},{'clave':'sc','nombre':'Supertaça de Futsal'},{'clave':'lc','nombre':'Taça da Liga de Futsal'},{'clave':'ucl','nombre':'UEFA Futsal Champions League'}],
  'divisiones': [{'nombre': 'Liga Placard', 'logo': None,
    'reglas': {'playoffs': {'equipos': 8, 'al_mejor_de': 3, 'final_al_mejor_de': 5}, 'descensos': 2, 'copas2': [{'nombre': 'Taça da Liga de Futsal', 'corte': 11}]},
    'clubes': [{'id': 'pt-'+i, 'nombre': n, 'estadio': e, 'ciudad': c, 'aforo': a, 'c1': c1, 'c2': c2, 'presupuesto': p,
                'valoracion': v, 'logo': SOFA % sf, 'palmares': PT_PAL.get(i, {}), 'jugadores': []}
               for i, n, e, c, a, c1, c2, p, v, sf in PT_CLUBES]}]}

db = {'tipo': 'golazo-db', 'paises': [{'nombre': 'España', 'codigo': 'ES', 'historicos': HIST,
      'competiciones': [dict({'clave': k, 'nombre': n}, **({'logo': COMP_LOGOS[k]} if k in COMP_LOGOS else {})) for k, n in COMPS],
      'divisiones': [{'nombre': 'Liga Prime Futsal', 'clubes': clubes, 'reglas': REGLAS,
      'logo': 'https://cdn.resfu.com/media/img/league_logos/primera-division-futbolsala.png?size=120x&lossy=1'}] + bajas}, PORTUGAL]}
for dv in db['paises'][0]['divisiones']:
    for c in dv['clubes']:
        if c['id'] in TITULOS_SEG: c['palmares'] = dict(c.get('palmares') or {}, seg=TITULOS_SEG[c['id']])
# conserva los avatares hechos en el editor (futsal.json exportado desde el juego)
def jugadores_de(base):
    for p in base['paises']:
        for dv in p['divisiones']:
            for c in dv['clubes']:
                for j in c.get('jugadores', []):
                    yield (c['id'], j['nombre']), j
if (D/'futsal.json').exists():
    previa = json.loads((D/'futsal.json').read_text(encoding='utf-8'))
    # países y divisiones que solo viven en futsal.json (Kazajistán, II Divisão): se conservan
    for p in previa['paises']:
        nuevo = next((q for q in db['paises'] if q['codigo'] == p['codigo']), None)
        if nuevo is None: db['paises'].append(p)
        else: nuevo['divisiones'] += [d for d in p['divisiones'] if d['nombre'] not in [x['nombre'] for x in nuevo['divisiones']] and p['codigo'] != 'ES']
    avatares = {k: j['avatar'] for k, j in jugadores_de(previa) if j.get('avatar')}
    for k, j in jugadores_de(db):
        if k in avatares: j['avatar'] = avatares[k]
    print(len(avatares), 'avatares conservados')
db['version'] = int(time.time())  # el juego carga sola la de GitHub si es más nueva
(D/'futsal.json').write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding='utf-8')
print(len(clubes), 'clubes,', sum(1 for c in clubes if c['logo']), 'con escudo')
