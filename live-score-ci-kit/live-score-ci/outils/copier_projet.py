#!/usr/bin/env python3
"""Copie les fichiers de l'application Live Score v2 (PHP) dans un dossier, par exemple votre depot.

    python  ../live-score-ci/outils/copier_projet.py  .      (PowerShell)
    python3 ../live-score-ci/outils/copier_projet.py  .      (Ubuntu / Linux)
"""
import os
import shutil
import sys

SRC = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
if len(sys.argv) != 2:
    sys.exit("Usage : python copier_projet.py DOSSIER_DESTINATION")
dest = sys.argv[1]
FICHIERS = ["Dockerfile", ".dockerignore", "compose.yaml", "README.md"]
DOSSIERS = ["public", "src", "data", "tests", "site-statique", "outils"]
for nom in FICHIERS:
    shutil.copy(os.path.join(SRC, nom), os.path.join(dest, nom))
for nom in DOSSIERS:
    shutil.copytree(os.path.join(SRC, nom), os.path.join(dest, nom), dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
print("Projet copie dans", os.path.abspath(dest))
