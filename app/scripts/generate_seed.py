import json, os, re

DOMAIN_TO_TAG = {
  "reseau": "Réseau",
  "linux": "Linux",
  "secu": "Sécurité",
  "devops": "DevOps",
  "sys": "Système",
  "systeme": "Système",
  "intro": "Système",
  "algo": "Algorithmique",
}

TOPIC_TO_TAG = {
  "ipv4": "IPv4",
  "ipv6": "IPv6",
  "dns": "DNS",
  "http": "HTTP",
  "https": "HTTPS",
  "cisco": "Cisco",
  "wireshark": "Wireshark",
  "docker": "Docker",
  "kubernetes": "Kubernetes",
  "terraform": "Terraform",
  "ci-cd": "CI/CD",
  "cicd": "CI/CD",
  "git": "Git",
  "monitoring": "Monitoring",
  "observabilite": "Observabilité",
  "jwt": "JWT",
  "owasp": "OWASP",
  "cryptographie": "Cryptographie",
  "pentest": "Pentest",
  "hardening": "Hardening",
  "sql": "SQL",
  "injection": "Injection",
  "recursivite": "Récursivité",
  "complexite": "Complexité",
  "big-o": "Big-O",
  "structures": "Structures",
  "programmation": "Programmation",
  "python": "Python",
  "reseau": "Réseau",
  "linux": "Linux",
  "secu": "Sécurité",
  "devops": "DevOps",
}

STOPWORDS = {
  "babbusteam",
  "collectif",
  "systeme",
  "système",
  "reseau",
  "réseau",
  "securite",
  "sécurité",
  "devops",
  "algorithmique",
  "programmation",
}


def _clean_title_from_filename(name: str) -> str:
    stem = os.path.splitext(name)[0]
    # remove prefix domain_
    stem = re.sub(r"^[a-z0-9]+_", "", stem, flags=re.I)
    # remove trailing _YYYY-MM_vN
    stem = re.sub(r"_(\d{4}-\d{2})_v\d+$", "", stem, flags=re.I)
    # turn separators into spaces
    stem = stem.replace("_", " ").replace("-", " ").replace("+", " ")
    stem = re.sub(r"\s{2,}", " ", stem).strip()
    # Title case but keep acronyms-ish tokens
    def fix(tok: str) -> str:
        up = tok.upper()
        if up in {"IPV4", "IPV6", "DNS", "HTTP", "HTTPS", "JWT", "OWASP", "SQL", "CI/CD"}:
            return up.replace("IPV", "IPv")
        return tok[:1].upper() + tok[1:]
    toks = [t for t in stem.split(" ") if t]
    return " ".join(fix(t) for t in toks)[:255] if toks else name[:255]


def _infer_tags_from_filename(name: str) -> list[str]:
    stem = os.path.splitext(name)[0]
    domain = stem.split("_", 1)[0].lower()
    tags: list[str] = []

    dom_tag = DOMAIN_TO_TAG.get(domain)
    if dom_tag:
        tags.append(dom_tag)

    # tokens from the remainder (after domain_)
    rest = re.sub(r"^[a-z0-9]+_", "", stem, flags=re.I)
    rest = re.sub(r"_(\d{4}-\d{2})_v\d+$", "", rest, flags=re.I)
    # keep + and _ as separators, split into tokens
    raw_tokens = re.split(r"[_+\\s-]+", rest.lower())
    for tok in raw_tokens:
        tok = tok.strip()
        if not tok or tok in STOPWORDS:
            continue
        tag = TOPIC_TO_TAG.get(tok)
        if tag and tag not in tags:
            tags.append(tag)
        if len(tags) >= 3:
            break

    return tags[:3]

UPLOADS_DIR = r"C:/PROJETS_VS_CODE/babus_2/Dev/uploads"
allowed_ext = {".pdf", ".md", ".txt"}
files = []
for name in sorted(os.listdir(UPLOADS_DIR)):
    if name in {"seed.json", ".gitkeep"}:
        continue
    p = os.path.join(UPLOADS_DIR, name)
    if not os.path.isfile(p):
        continue
    ext = os.path.splitext(name)[1].lower()
    if ext not in allowed_ext:
        continue

    title = _clean_title_from_filename(name)
    tags = _infer_tags_from_filename(name)

    files.append({
        "filename": name,
        "titre": title,
        "description": "Import automatique (POC)",
        "tags": tags,
    })

out = {
  "version": 1,
  "defaults": {"description": "Import automatique (POC)"},
  "files": files,
}

with open(os.path.join(UPLOADS_DIR, "seed.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
    f.write("\n")

print(f"Wrote {len(files)} entries to seed.json")
