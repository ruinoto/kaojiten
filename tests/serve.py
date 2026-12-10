"""Local static test server implementing generated GitLab Pages redirects."""
import http.server,pathlib,sys
from urllib.parse import urlsplit
root=pathlib.Path('_site').resolve()
redirects={line.split()[0]:line.split()[1] for line in (root/'_redirects').read_text().splitlines()}
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(root),**kwargs)
 def do_GET(self):
  target=redirects.get(urlsplit(self.path).path)
  if target:
   self.send_response(301);self.send_header('Location',target);self.end_headers();return
  super().do_GET()
 def log_message(self,*args):pass
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),Handler).serve_forever()
