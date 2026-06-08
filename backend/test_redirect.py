import urllib.request, json

class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

opener = urllib.request.build_opener(NoRedirectHandler)

# Test without trailing slash
req = urllib.request.Request('http://127.0.0.1:8050/api/students')
try:
    r = opener.open(req)
    print(f'sin slash: status {r.status}')
    print(f'body: {r.read()[:100]}')
except urllib.error.HTTPError as e:
    print(f'sin slash: HTTP {e.code}')
    for k, v in e.headers.items():
        print(f'  {k}: {v}')

# Test with trailing slash
r = urllib.request.urlopen('http://127.0.0.1:8050/api/students/')
data = json.loads(r.read())
print(f'\ncon slash: status {r.status}, {len(data)} estudiantes')
