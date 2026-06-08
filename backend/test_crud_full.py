import urllib.request, json, time

BASE = 'http://127.0.0.1:8030'

TEST_STUDENTS = [
    {'nombre': 'Lucia', 'apellido': 'Fernandez', 'edad': 21, 'carrera': 'Ingenieria Civil', 'correo': 'lucia.fernandez@email.com'},
    {'nombre': 'Diego', 'apellido': 'Torres', 'edad': 24, 'carrera': 'Administracion', 'correo': 'diego.torres@email.com'},
    {'nombre': 'Sofia', 'apellido': 'Castillo', 'edad': 19, 'carrera': 'Psicologia', 'correo': 'sofia.castillo@email.com'},
]

ids = []

print('=== PRUEBA DE RENDIMIENTO: CREATE ===')
for s in TEST_STUDENTS:
    t0 = time.time()
    data = json.dumps(s).encode('utf-8')
    req = urllib.request.Request(f'{BASE}/api/students/', data=data,
                                 headers={'Content-Type': 'application/json'})
    resp = urllib.request.urlopen(req)
    result = json.loads(resp.read())
    elapsed = (time.time() - t0) * 1000
    ids.append(result['id'])
    print(f'  {s["nombre"]:8s} -> ID: {result["id"]} ({elapsed:.0f}ms)')

print()
print('=== PRUEBA DE RENDIMIENTO: LIST ===')
t0 = time.time()
req = urllib.request.Request(f'{BASE}/api/students/')
resp = urllib.request.urlopen(req)
lista = json.loads(resp.read())
elapsed = (time.time() - t0) * 1000
print(f'  {len(lista)} estudiantes obtenidos en {elapsed:.0f}ms')
for s in lista:
    print(f'  - {s["nombre"]} {s["apellido"]} | {s["carrera"]} | {s["correo"]}')

print()
print('=== PRUEBA: UPDATE ===')
first_id = ids[0]
t0 = time.time()
update = json.dumps({'edad': 22, 'carrera': 'Ingenieria de Sistemas'}).encode('utf-8')
req = urllib.request.Request(f'{BASE}/api/students/{first_id}', data=update,
                             headers={'Content-Type': 'application/json'}, method='PUT')
resp = urllib.request.urlopen(req)
result = json.loads(resp.read())
elapsed = (time.time() - t0) * 1000
print(f'  {result["message"]} ({elapsed:.0f}ms)')

print()
print('=== PRUEBA: DELETE ===')
last_id = ids[-1]
t0 = time.time()
req = urllib.request.Request(f'{BASE}/api/students/{last_id}', method='DELETE')
resp = urllib.request.urlopen(req)
result = json.loads(resp.read())
elapsed = (time.time() - t0) * 1000
print(f'  {result["message"]} ({elapsed:.0f}ms)')

print()
print('=== VERIFICACION FINAL ===')
req = urllib.request.Request(f'{BASE}/api/students/')
resp = urllib.request.urlopen(req)
lista = json.loads(resp.read())
print(f'  {len(lista)} estudiantes restantes en Firestore')
for s in lista:
    print(f'  - {s["nombre"]} {s["apellido"]} (edad: {s["edad"]}, carrera: {s["carrera"]})')

print()
print('=== TODAS LAS PRUEBAS EXITOSAS ===')
print('CRUD optimizado funcionando correctamente con Firebase Firestore')
