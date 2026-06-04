# dir-bruteforcer

Web directory brute forcer. Checks a list of common paths against a target and shows which ones respond. No dependencies, just python 3.

## Usage

```bash
# built-in wordlist
python3 dir_brute.py https://example.com

# custom wordlist
python3 dir_brute.py https://example.com -w /usr/share/seclists/Discovery/Web-Content/common.txt

# with extensions
python3 dir_brute.py https://example.com -w wordlist.txt -x .php,.html,.bak

# more threads
python3 dir_brute.py https://example.com -w wordlist.txt -t 50
```

Shows 200, 301, 302, 403, 401 responses. 200s get flagged with `<---`

## Wordlists

```bash
sudo apt install seclists
# /usr/share/seclists/Discovery/Web-Content/common.txt
# /usr/share/seclists/Discovery/Web-Content/directory-list-2.3-medium.txt
```

---

> authorised testing only

---

made by [Shajidul Shourov](https://github.com/shajidulshourov)
