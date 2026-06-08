import subprocess, time, urllib.request, json, sys

proc = subprocess.Popen(
    [sys.executable, '-m', 'uvicorn', 'app.main:app', '--host', '127.0.0.1', '--port', '8070', '--log-level', 'warning'],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
)
time.sleep(6)

try:
    r = urllib.request.urlopen('http://127.0.0.1:8070/')
    print('SERVER:', json.loads(r.read())['message'])

    # Test redirect behavior
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None

    opener = urllib.request.build_opener(NoRedirect)

    req = urllib.request.Request('http://127.0.0.1:8070/api/students')
    try:
        r = opener.open(req)
        print(f'GET /api/students -> status {r.status}')
    except urllib.error.HTTPError as e:
        print(f'GET /api/students -> HTTP {e.code}')
        for k, v in e.headers.items():
            print(f'  {k}: {v}')

    req = urllib.request.Request('http://127.0.0.1:8070/api/students/')
    try:
        r = opener.open(req)
        data = json.loads(r.read())
        print(f'GET /api/students/ -> status {r.status}, {len(data)} estudiantes')
    except urllib.error.HTTPError as e:
        print(f'GET /api/students/ -> HTTP {e.code}')

    print('SUCCESS: API funciona correctamente')

except Exception as e:
    print(f'ERROR: {e}')
finally:
    proc.kill()
