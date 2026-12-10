"""Local static test server implementing generated GitLab Pages redirects."""
import http.server,pathlib,sys
from urllib.parse import urlsplit
root=pathlib.Path('_site').resolve()
base=sys.argv[2] if len(sys.argv)>2 else '/'
assert base.startswith('/') and base.endswith('/')
redirects={line.split()[0]:line.split()[1] for line in (root/'_redirects').read_text().splitlines()}
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(root),**kwargs)
 def do_GET(self):
  target=redirects.get(urlsplit(self.path).path)
  if target:
   self.send_response(301);self.send_header('Location',target);self.end_headers();return
  if not urlsplit(self.path).path.startswith(base):
   self.send_error(404);return
  self.path='/'+self.path[len(base):]
  super().do_GET()
 def log_message(self,*args):pass
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),Handler).serve_forever()
