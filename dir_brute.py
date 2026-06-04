#!/usr/bin/env python3
# author: Shajidul Shourov

import urllib.request
import urllib.error
import ssl
import sys
import argparse
import concurrent.futures
from datetime import datetime


default_words = [
    "admin", "login", "dashboard", "portal", "api",
    "backup", "test", "dev", "old", "new", "temp",
    "config", "db", "sql", "upload", "uploads", "files",
    "robots.txt", "sitemap.xml", ".env", ".git",
    "wp-admin", "wp-login.php", "phpmyadmin",
    "server-status", "phpinfo.php", "console",
    "docs", "swagger", "graphql", "api/v1", "api/v2",
    "static", "assets", "images", "css", "js",
    "user", "users", "account", "register",
    "secret", "private", "internal", "debug",
    "logs", "log", "error", "info", "health", "status",
    "api/v1", "api/v2", "api/v3", "api/docs", "api/swagger",
    "v1", "v2", "graphql/console", "actuator", "actuator/env",
    "metrics", "trace", "manage", "management",
]


def check_url(url):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, context=ctx, timeout=5) as r:
            return url, r.status, len(r.read())
    except urllib.error.HTTPError as e:
        return url, e.code, 0
    except:
        return url, 0, 0


def main():
    parser = argparse.ArgumentParser(description="directory brute forcer")
    parser.add_argument("url", help="target url e.g. https://example.com")
    parser.add_argument("-w", "--wordlist", help="wordlist file")
    parser.add_argument("-x", "--ext", default="", help="extensions e.g. .php,.html")
    parser.add_argument("-t", "--threads", type=int, default=20)
    args = parser.parse_args()

    base = args.url.rstrip("/")

    if args.wordlist:
        with open(args.wordlist) as f:
            words = [l.strip() for l in f if l.strip()]
    else:
        words = default_words
        print("[i] using built-in wordlist, use -w for a proper one")

    exts = [""] + [e if e.startswith(".") else f".{e}" for e in args.ext.split(",") if e]

    urls = [f"{base}/{w}{e}" for w in words for e in exts]
    print(f"[*] {base}")
    print(f"[*] {len(urls)} requests\n")

    found = []
    start = datetime.now()

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.threads) as ex:
        for url, code, size in ex.map(check_url, urls):
            if code in (200, 301, 302, 403, 401):
                path = url.replace(base, "")
                note = " <---" if code == 200 else ""
                print(f"  [{code}] {path} ({size}b){note}")
                found.append((code, path))

    elapsed = (datetime.now() - start).total_seconds()
    print(f"\n[+] done in {elapsed:.1f}s, {len(found)} results")


if __name__ == "__main__":
    main()
