#!/usr/bin/env python3
"""Lit projet/plan.toml : validation, export pour le tableau de bord, requetes.

Usage :
  python3 scripts/plan.py check                      valide le plan (code 1 si erreur)
  python3 scripts/plan.py export [SORTIE]            ecrit le JSON du tableau de bord
  python3 scripts/plan.py taches [--qui ID] [--jalon ID] [--lot L] [--statut S] [--priorite P] [--ouvertes]
  python3 scripts/plan.py prochain                   prochain jalon et ses taches ouvertes

Bibliotheque standard uniquement (Python 3.11+).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import tomllib
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PLAN = RACINE / "projet" / "plan.toml"
SORTIE = RACINE / "docs" / "tableau-de-bord" / "data.json"
STATUTS = {"propose", "a-faire", "en-cours", "bloque", "fait"}
LOTS = {"gestion", "cdc", "produit", "qualite", "exploitation", "docs", "forum", "depot"}
STATUTS_DECISION = {"ouverte", "tranchee"}
PRIORITES = {"must", "should", "could", "wont"}


def charger() -> dict:
    with PLAN.open("rb") as f:
        return tomllib.load(f)


def verifier(plan: dict) -> list[str]:
    erreurs: list[str] = []
    membres = {m["id"] for m in plan.get("equipe", [])}
    jalons = {}
    for j in plan.get("jalons", []):
        if j["id"] in jalons:
            erreurs.append(f"jalon {j['id']} en double")
        try:
            jalons[j["id"]] = dt.date.fromisoformat(j["date"])
        except ValueError:
            erreurs.append(f"jalon {j['id']} : date invalide {j['date']!r}")
    vues = set()
    for t in plan.get("taches", []):
        tid = t.get("id", "?")
        if tid in vues:
            erreurs.append(f"tache {tid} en double")
        vues.add(tid)
        for champ in ("titre", "lot", "jalon", "statut"):
            if not t.get(champ):
                erreurs.append(f"tache {tid} : champ {champ} manquant")
        if t.get("jalon") and t["jalon"] not in jalons:
            erreurs.append(f"tache {tid} : jalon inconnu {t['jalon']!r}")
        if "responsable" in t:
            erreurs.append(f"tache {tid} : `responsable` remplace par la liste `responsables`")
        resp = t.get("responsables", [])
        if not isinstance(resp, list):
            erreurs.append(f"tache {tid} : `responsables` doit etre une liste")
        else:
            for r in resp:
                if r not in membres:
                    erreurs.append(f"tache {tid} : responsable inconnu {r!r}")
            if len(set(resp)) != len(resp):
                erreurs.append(f"tache {tid} : responsable en double")
        if t.get("priorite") not in PRIORITES:
            erreurs.append(f"tache {tid} : priorite {t.get('priorite')!r} hors de {sorted(PRIORITES)}")
        if t.get("statut") and t["statut"] not in STATUTS:
            erreurs.append(f"tache {tid} : statut {t['statut']!r} hors de {sorted(STATUTS)}")
        if t.get("lot") and t["lot"] not in LOTS:
            erreurs.append(f"tache {tid} : lot {t['lot']!r} hors de {sorted(LOTS)}")
        if t.get("echeance"):
            try:
                dt.date.fromisoformat(t["echeance"])
            except ValueError:
                erreurs.append(f"tache {tid} : echeance invalide {t['echeance']!r}")
    for d in plan.get("decisions", []):
        if d.get("statut") not in STATUTS_DECISION:
            erreurs.append(f"decision {d.get('id')} : statut {d.get('statut')!r} hors de {sorted(STATUTS_DECISION)}")
        if d.get("statut") == "tranchee" and not d.get("decision"):
            erreurs.append(f"decision {d.get('id')} : tranchee sans texte de decision")
    return erreurs


def echeance(tache: dict, jalons: dict) -> str:
    return tache.get("echeance") or jalons[tache["jalon"]]["date"]


def exporter(plan: dict) -> dict:
    jalons = {j["id"]: j for j in plan["jalons"]}
    taches = [dict(t, echeance=echeance(t, jalons), responsables=t.get("responsables", [])) for t in plan["taches"]]
    return {
        "genere_le": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
        "projet": plan["projet"],
        "equipe": plan["equipe"],
        "jalons": sorted(plan["jalons"], key=lambda j: j["date"]),
        "taches": taches,
        "rendus": plan.get("rendus", []),
        "decisions": plan.get("decisions", []),
    }


def afficher(taches: list[dict]) -> None:
    for t in taches:
        qui = ",".join(t.get("responsables", [])) or "personne"
        print(f"{t['id']}  {t['statut']:<8}  {t['priorite']:<6}  {t.get('lot', ''):<12}  {t['jalon']:<3}  {t['echeance']}  {qui:<14}  {t['titre']}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    ex = sub.add_parser("export")
    ex.add_argument("sortie", nargs="?", default=str(SORTIE))
    ta = sub.add_parser("taches")
    ta.add_argument("--qui", help="id d'equipe, ou \"\" pour les taches non attribuees")
    ta.add_argument("--priorite", choices=sorted(PRIORITES))
    ta.add_argument("--jalon")
    ta.add_argument("--statut", choices=sorted(STATUTS))
    ta.add_argument("--lot", choices=sorted(LOTS))
    ta.add_argument("--ouvertes", action="store_true", help="exclut les taches faites")
    sub.add_parser("prochain")
    args = ap.parse_args()

    plan = charger()
    erreurs = verifier(plan)
    if erreurs:
        print("plan.toml invalide :", *erreurs, sep="\n  - ", file=sys.stderr)
        return 1
    if args.cmd == "check":
        print(f"plan.toml valide : {len(plan['taches'])} taches, {len(plan['jalons'])} jalons.")
        return 0

    data = exporter(plan)
    if args.cmd == "export":
        sortie = Path(args.sortie)
        sortie.parent.mkdir(parents=True, exist_ok=True)
        sortie.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"ecrit : {sortie}")
        return 0

    taches = data["taches"]
    if args.cmd == "taches":
        if args.qui is not None:
            taches = [t for t in taches if (args.qui in t["responsables"] if args.qui else not t["responsables"])]
        if args.priorite:
            taches = [t for t in taches if t["priorite"] == args.priorite]
        if args.jalon:
            taches = [t for t in taches if t["jalon"] == args.jalon]
        if args.lot:
            taches = [t for t in taches if t.get("lot") == args.lot]
        if args.statut:
            taches = [t for t in taches if t["statut"] == args.statut]
        if args.ouvertes:
            taches = [t for t in taches if t["statut"] != "fait"]
        afficher(sorted(taches, key=lambda t: (t["echeance"], t["id"])))
        return 0

    aujourd_hui = dt.date.today().isoformat()
    for j in data["jalons"]:
        ouvertes = [t for t in taches if t["jalon"] == j["id"] and t["statut"] != "fait"]
        if j["date"] >= aujourd_hui or ouvertes:
            print(f"Prochain jalon : {j['id']} {j['titre']} le {j['date']} ({len(ouvertes)} taches ouvertes)")
            afficher(ouvertes)
            return 0
    print("Aucun jalon a venir.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
