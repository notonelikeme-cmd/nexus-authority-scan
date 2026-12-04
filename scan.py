"""List owner- and role-controlled functions in a verified contract.

Reads verified source from Sourcify (no API key). Reports the functions
that can mint, burn, freeze, blacklist, pause, change fees or upgrade,
and which modifier or check guards each one. A starting point for review,
not a security verdict.
"""
import json
import re
import sys
import urllib.request

SOURCIFY = "https://sourcify.dev/server/v2/contract/{chain}/{address}?fields=sources,abi"
RISKY = re.compile(
    r"mint|burn|freeze|blacklist|blocklist|pause|unpause|fee|upgrade|withdraw|rescue|setOwner|transferOwnership",
    re.IGNORECASE,
)
KEYWORDS = {"public", "external", "internal", "private", "view", "pure", "payable", "virtual", "override", "returns", "nonReentrant"}


def fetch(chain, address):
    if not re.fullmatch(r"\d{1,6}", chain):
        raise ValueError("chain must be a numeric chain id")
    if not re.fullmatch(r"0x[0-9a-fA-F]{40}", address):
        raise ValueError("address must be a 0x-prefixed 20-byte hex string")
    url = SOURCIFY.format(chain=chain, address=address)
    with urllib.request.urlopen(url, timeout=30) as resp:
        return json.loads(resp.read())


def scan(sources):
    findings = []
    for path, meta in sources.items():
        if path.startswith(("lib/", "node_modules/")):
            continue
        for match in re.finditer(r"function\s+(\w+)\s*\(([^)]*)\)([^{;]*)[{;]", meta.get("content", "")):
            name, modifiers = match.group(1), match.group(3)
            if not RISKY.search(name):
                continue
            words = re.findall(r"\b\w+\b", re.sub(r"returns\s*\([^)]*\)", "", modifiers))
            guards = [w for w in words if w not in KEYWORDS]
            findings.append((path, name, guards or ["NO MODIFIER: check body"]))
    return findings


def main():
    if len(sys.argv) != 3:
        print("usage: python3 scan.py <chain_id> <0xaddress>")
        sys.exit(1)
    data = fetch(sys.argv[1], sys.argv[2])
    sources = data.get("sources", {})
    if not sources:
        print("No verified source found on Sourcify for this address.")
        sys.exit(2)
    rows = scan(sources)
    print(f"{len(sources)} source files, {len(rows)} risky functions")
    for path, name, guard in rows:
        print(f"  {name:32s} {', '.join(guard):28s} {path}")


if __name__ == "__main__":
    main()
