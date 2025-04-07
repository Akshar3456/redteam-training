# 🔥 Red Team Cheatsheet

## Enumeration
nmap -sC -sV -oN scan.txt [IP]
ffuf -u https://target/FUZZ -w wordlist.txt

## Privilege Escalation
sudo -l
find / -perm -4000 2>/dev/null

## Web Exploits
python3 -m http.server
curl -X POST -d 'cmd=id' http://target
