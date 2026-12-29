"""Pure reference rule compiler; no network access or app settings modification."""
import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def normalize(host):
    if not isinstance(host, str):
        raise ValueError("domain must be text")
    host = host.strip().lower().removesuffix(".")
    if not 1 <= len(host) <= 253 or "." not in host or re.fullmatch(r"[0-9]+(?:\.[0-9]+){3}", host):
        raise ValueError("invalid domain")
    if any(not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label) for label in host.split(".")):
        raise ValueError("invalid domain label")
    return host

def suffix_matches(host, domain):
    h, d = normalize(host), normalize(domain)
    return h == d or h.endswith("." + d)

def canonical_hosts(hosts):
    if not isinstance(hosts,list) or len(hosts)>1000:
        raise ValueError("domain list invalid or too large")
    return sorted(set(map(normalize, hosts)))

def dns_decision(host, *, enabled, blocked, allowed):
    """Reference only: caller must handle DNS and local VPN lifecycle separately."""
    if not enabled:
        return "allow"
    try:
        host = normalize(host)
    except ValueError:
        return "allow"  # do not break local or otherwise unsupported names
    if any(suffix_matches(host,d) for d in canonical_hosts(allowed)):
        return "allow"
    return "block" if any(suffix_matches(host,d) for d in canonical_hosts(blocked)) else "allow"

def safari_baseline(domains, *, enabled=False):
    """Emit starter third-party rules. No per-site exceptions until native WebKit testing."""
    if not enabled:return []
    result=[]
    for d in canonical_hosts(domains):
        # A suffix of a host, not a substring of a URL, and no credential section.
        pattern=r"^https?://([a-zA-Z0-9-]+\.)*"+d.replace(".",r"\.")+r"(:[0-9]+)?([/?#]|$)"
        result.append({"trigger":{"url-filter":pattern,"load-type":["third-party"]},"action":{"type":"block"}})
    return result

def load_baseline():
    doc=json.loads((ROOT/"rules/baseline.json").read_text())
    if doc.get("schemaVersion")!=1:raise ValueError("unsupported schema")
    return canonical_hosts(doc["domains"])
