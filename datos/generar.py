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
COMPS = [('league','Primera División'),('cup','Copa de España'),('sc','Supercopa de España'),('kingcup','Copa del Rey'),
         ('ucl','UEFA Futsal Champions League'),('cwc','Recopa de Europa'),('ic','Copa Intercontinental')]
# logos de competición (los usa la cabecera de la pantalla de competición)
COMP_LOGOS = {
 'league': 'https://cdn.resfu.com/media/img/league_logos/primera-division-futbolsala.png?size=120x&lossy=1',
 'cup': 'https://cdn.resfu.com/media/img/league_logos/copa-espana-futsal.png?size=120x&lossy=1',
 'sc': 'https://cdn.resfu.com/media/img/league_logos/rfef-super-copa-espa%C3%B1a-futbol-.png?size=120x&lossy=1',
}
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


# ---- divisiones inferiores (Segunda, Segunda B y Tercera) ----
import divisiones as _DIV
def _slug(t):
    import unicodedata, re
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')
PALETA = [('#c8102e','#ffffff'),('#0a4595','#ffffff'),('#00843d','#ffffff'),('#f2c200','#1a1a1a'),
          ('#e35205','#ffffff'),('#5b2d8e','#ffffff'),('#00a3ad','#ffffff'),('#111111','#f2c200'),
          ('#ffffff','#0a4595'),('#8a1538','#ffffff'),('#6cace4','#111111'),('#d50032','#111111')]
NIVEL = {'Segunda División': (64, 72), 'Segunda División B': (56, 62), 'Tercera División': (36, 46)}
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
 'Industrias Santa Coloma B': 'Catgas Energía A',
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
 'Alzira FS': ("Palau d'Esports d'Alzira", 'Alzira', 2800, '#00529f', B, .35, .45),
 'Barça Atlétic': ('Ciutat Esportiva Joan Gamper', 'Sant Joan Despí', 1000, '#004d98', '#a50044', .4, .55),
 'Burela FS': ('Pabellón Municipal de Vista Alegre', 'Burela', 1400, '#ff6600', A, .4, .5),
 'CD Avanza Jaén': ('Pabellón Municipal de La Salobreja', 'Jaén', 1400, '#ffcd00', A, .25, .35),
 'CD Leganés FS': ('Pabellón Deportivo Europa', 'Leganés', 4250, '#004b87', B, .22, .3),
 'Ciudad de Móstoles FS': ('Pabellón Eva Manguán (Villafontana)', 'Móstoles', 400, '#00843d', B, .2, .28),
 'ElPozo Ciudad de Murcia': ('Palacio de los Deportes de Murcia', 'Murcia', 7450, '#d50032', B, .3, .4),
 'Entrerríos Zaragoza': ('Centro Deportivo Municipal La Granja', 'Zaragoza', 1000, A, B, .22, .3),
 'Gasifred Atlético': ('Pabellón Polideportivo Sa Blanca Dona', 'Ibiza', 500, '#0055a5', B, .25, .35),
 'Mataró Futsal': ('Pavelló Teresa Maria Roca i Vallmajor', 'Mataró', 1000, '#d50032', B, .18, .25),
 'Melistar Futsal': ('Pabellón Javier Imbroda Ortiz', 'Melilla', 2900, '#00529f', '#ffcd00', .35, .48),
 'Sala 5 Martorell': ('Pabellón Deportivo Municipal de Martorell', 'Martorell', 2000, '#d50032', '#101820', .22, .3),
 'Union África Ceutí': ('Pabellón Guillermo Molina Ríos', 'Ceuta', 1000, B, '#101820', .35, .48),
 'Xerez Toyota Nimauto': ('Polideportivo José María Ruiz-Mateos', 'Jerez de la Frontera', 1650, '#004c97', B, .22, .3),
 'Zambu Pinatar': ('Pabellón Príncipe de Asturias', 'San Pedro del Pinatar', 500, '#004b87', '#ffcd00', .22, .3),
 'C.F.S Ribera Navarra': ('Pabellón Ciudad de Tudela', 'Tudela', 1200, '#ff6600', '#101820', .38, .48),
}
# Segunda División B, en el orden de divisiones.py: comienzo del nombre|pista|ciudad|color1|color2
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
Industrias|Pavelló Nou|Santa Coloma de Gramenet|FFFFFF|0055A5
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
CATEGORIAS = json.loads((D/'categorias.json').read_text(encoding='utf-8'))
AFORO_B = iter(CATEGORIAS['segunda_b'])
# Tercera División: grupo -> [nombre, pista, aforo, color1, color2, presupuesto en millones]
def _clave(s):
    s = unicodedata.normalize('NFD', re.sub(r'\(.*?\)', '', s)).lower()
    s = re.sub(r' (fs|ke|melilla)\s*$', '', s.strip())
    return re.sub(r'[^a-z0-9]', '', s).replace('eurosiris', 'eurosisis').replace('talayuela', 'tarayuela')
TERCERA = {(int(g), _clave(r[0])): r for g, filas_g in CATEGORIAS['tercera'].items() for r in filas_g}
bajas = []
for nombre_div, lista in _DIV.divisiones():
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
                      'logo': _DIV.LOGOS.get(nombre),
                      'jugadores': [], 'palmares': {}}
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
        filas.append(fila)
    idx = len(bajas)
    for f in filas:
        if idx == 0:
            f['zona'] = ZONA_P.get(f['nombre'], 3)
        elif idx <= 6:
            f['zona'] = ZONA_2B[idx-1]
        else:
            f['zona'] = ZONA_3A[min(len(ZONA_3A)-1, idx-7)]
    bajas.append({'nombre': nombre_div, 'clubes': filas, 'reglas': None, 'logo': LOGO_DIV.get(base)})
assert not TERCERA, list(TERCERA)[:5]
print(sum(len(d['clubes']) for d in bajas), 'clubes en divisiones inferiores,', sum(1 for d in bajas for c in d['clubes'] if c.get('logo')), 'con logo')

db = {'tipo': 'golazo-db', 'paises': [{'nombre': 'España', 'codigo': 'ES', 'historicos': HIST,
      'competiciones': [dict({'clave': k, 'nombre': n}, **({'logo': COMP_LOGOS[k]} if k in COMP_LOGOS else {})) for k, n in COMPS],
      'divisiones': [{'nombre': 'Primera División', 'clubes': clubes, 'reglas': REGLAS,
      'logo': 'https://cdn.resfu.com/media/img/league_logos/primera-division-futbolsala.png?size=120x&lossy=1'}] + bajas}]}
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
