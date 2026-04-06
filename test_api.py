import urllib.request
import urllib.parse
import json

def post_req(url):
    req = urllib.request.Request(url, method="POST")
    try:
        with urllib.request.urlopen(req) as res:
            print(res.status, res.read().decode())
    except urllib.error.URLError as e:
        print(e)
        if hasattr(e, 'read'):
            print(e.read().decode())

print("Registering...")
post_req("http://127.0.0.1:8000/users/register?email=test12@example.com&password=test")

print("Logging in...")
post_req("http://127.0.0.1:8000/users/login?email=test12@example.com&password=test")
