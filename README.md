# Mes Finances — canal de synchronisation

Branche indépendante du reste du dépôt : elle ne contient que les données **chiffrées** (AES-256-GCM, clé dérivée par PBKDF2-HMAC-SHA256) de l'appli Android « Mes Finances ».
Sans le code de synchronisation, `finances.enc.json` est illisible. L'appli My Coach (branche `main`) n'est pas concernée.

- `finances.enc.json` : données lues par l'appli (bouton Synchroniser)
- `kit.enc.json` : outils de mise à jour (chiffrés avec le même code)
- `decrypt.py` : `python3 decrypt.py <CODE> kit.enc.json kit.zip`
