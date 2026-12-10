import http.server, functools, os, webbrowser
here = os.path.dirname(os.path.abspath(__file__))
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=here)
for port in range(8000, 8020):
    try:
        server = http.server.ThreadingHTTPServer(("127.0.0.1", port), H); break
    except OSError:
        pass
else:
    raise SystemExit("No free port between 8000 and 8019")
url = f"http://localhost:{port}"
print("Running at", url, "- press Ctrl+C to stop")
webbrowser.open(url)
server.serve_forever()
