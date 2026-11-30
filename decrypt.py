"""Déchiffre un fichier de la branche mes-finances-sync (PBKDF2-HMAC-SHA256 → AES-256-GCM, contenu gzip).

python3 decrypt.py <CODE> kit.enc.json kit.zip
"""
import sys, json, gzip, base64, re
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def decrypt(code, env):
    salt, iv, ct = (base64.b64decode(env[k]) for k in ('salt', 'iv', 'ct'))
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt,
                     iterations=env.get('iter', 120000)).derive(re.sub(r'[^A-Z0-9]', '', code.upper()).encode())
    raw = AESGCM(key).decrypt(iv, ct, None)
    return gzip.decompress(raw) if env.get('z') == 'gzip' else raw


if __name__ == '__main__':
    code, src, dst = sys.argv[1:4]
    open(dst, 'wb').write(decrypt(code, json.load(open(src))))
    print('déchiffré →', dst)
