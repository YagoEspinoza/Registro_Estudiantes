"""End-to-end test: start backend, simulate Angular HTTP calls, check for issues."""
import subprocess, time, urllib.request, json, sys, http.client, socket

# Start backend
proc = subprocess.Popen(
    [sys.executable, '-m', 'uvicorn', 'app.main:app', '--host', '127.0.0.1', '--port', '8080', '--log-level', 'warning'],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
)
time.sleep(6)

errors = []

try:
    # 1. Test root
    r = urllib.request.urlopen('http://127.0.0.1:8080/')
    assert r.status == 200, f"Root should be 200, got {r.status}"
    print('[OK] GET / -> 200')

    # 2. Test GET /api/students/ (with slash)
    r = urllib.request.urlopen('http://127.0.0.1:8080/api/students/')
    data = json.loads(r.read())
    assert isinstance(data, list), f"Should return list, got {type(data)}"
    print(f'[OK] GET /api/students/ -> 200, {len(data)} students, data is list')
    if data:
        s = data[0]
        required = ['id', 'nombre', 'apellido', 'edad', 'carrera', 'correo']
        for key in required:
            assert key in s, f"Missing key '{key}' in student: {s}"
        print(f'[OK] Student has all required keys: {required}')

    # 3. Test GET /api/students (without slash - what Angular does)
    # Use a connection directly to see the raw redirect
    conn = http.client.HTTPConnection('127.0.0.1', 8080)
    conn.request('GET', '/api/students', headers={'Accept': 'application/json'})
    resp = conn.getresponse()
    body = resp.read()
    status = resp.status
    if status == 307:
        print(f'[WARN] GET /api/students -> 307 redirect (angular gets redirected)')
        location = resp.getheader('Location', '')
        print(f'       Location: {location}')
        # Follow redirect manually
        r = urllib.request.urlopen(location)
        data = json.loads(r.read())
        assert isinstance(data, list)
        print(f'[OK] Following redirect -> 200, {len(data)} students')
    elif status == 200:
        data = json.loads(body)
        print(f'[OK] GET /api/students -> 200, {len(data)} students')
    else:
        errors.append(f"Unexpected status {status} for GET /api/students")

    conn.close()

    # 4. Test POST /api/students (with actual data)
    test_student = json.dumps({
        'nombre': 'Test', 'apellido': 'User', 'edad': 20,
        'carrera': 'Testing', 'correo': 'test@test.com'
    }).encode('utf-8')
    req = urllib.request.Request(
        'http://127.0.0.1:8080/api/students/', data=test_student,
        headers={'Content-Type': 'application/json'}
    )
    r = urllib.request.urlopen(req)
    result = json.loads(r.read())
    assert 'id' in result, f"POST should return id, got {result}"
    print(f'[OK] POST /api/students/ -> 200, id={result["id"]}')

    # 5. Delete the test student
    student_id = result['id']
    req = urllib.request.Request(f'http://127.0.0.1:8080/api/students/{student_id}', method='DELETE')
    r = urllib.request.urlopen(req)
    result = json.loads(r.read())
    assert 'eliminado' in result.get('message', '')
    print(f'[OK] DELETE /api/students/{student_id} -> 200')

    # Summary
    if errors:
        print(f'\nERRORS FOUND:')
        for e in errors:
            print(f'  - {e}')
        sys.exit(1)
    else:
        print(f'\nALL CHECKS PASSED - Backend API is working correctly')

except Exception as e:
    print(f'\nERROR: {e}')
    sys.exit(1)
finally:
    proc.kill()
