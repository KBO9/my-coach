"""Déchiffre un fichier de la branche mes-finances-sync (AES-256-GCM, PBKDF2-HMAC-SHA256, gzip).

python3 decrypt.py <CODE> kit.enc.json kit.zip
"""
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 120000
b64 = lambda b: base64.b64encode(b).decode()


def norm(code):
    return re.sub(r'[^A-Z0-9]', '', code.upper())


def key(code, salt, it):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=it).derive(norm(code).encode())


def encrypt(code, raw: bytes, meta=None):
    salt, iv = os.urandom(16), os.urandom(12)
    ct = AESGCM(key(code, salt, ITER)).encrypt(iv, gzip.compress(raw, 9), None)
    env = dict(v=1, alg="AES-256-GCM", kdf="PBKDF2-HMAC-SHA256", iter=ITER, z="gzip", salt=b64(salt), iv=b64(iv), ct=b64(ct))
    if meta: env.update(meta)
    return env


def decrypt(code, env):
    salt, iv, ct = (base64.b64decode(env[k]) for k in ('salt', 'iv', 'ct'))
    raw = AESGCM(key(code, salt, env.get('iter', ITER))).decrypt(iv, ct, None)
    return gzip.decompress(raw) if env.get('z') == 'gzip' else raw


if __name__ == '__main__':
    code, src, dst = sys.argv[1:4]
    open(dst, 'wb').write(decrypt(code, json.load(open(src))))
    print('déchiffré →', dst)
