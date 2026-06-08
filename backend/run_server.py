import subprocess, time, urllib.request, json, sys, signal

proc = subprocess.Popen([
    sys.executable, '-m', 'uvicorn', 'app.main:app',
    '--host', '127.0.0.1', '--port', '8030', '--log-level', 'warning'
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

time.sleep(6)
try:
    r = urllib.request.urlopen('http://127.0.0.1:8030/')
    print('SERVER:', json.loads(r.read())['message'])
    print('PID:', proc.pid)
except Exception as e:
    print('Error:', e)
    proc.kill()
    sys.exit(1)
