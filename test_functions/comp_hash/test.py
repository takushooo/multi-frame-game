from PIL import Image
import hashlib
import imagehash

mainhash = imagehash.dhash(Image.open('main.png'))
shash = imagehash.dhash(Image.open('sub0s.png'))
dhash = imagehash.dhash(Image.open('sub0d.png'))
fhash = imagehash.dhash(Image.open('sub0f.png'))

print('s: '+str(mainhash == shash)+' / dist: '+str(mainhash - shash))
tmp = str(shash)+'s'
hs = hashlib.md5(tmp.encode()).hexdigest()
print(hs)

print('d: '+str(mainhash == dhash)+' / dist: '+str(mainhash - dhash))
tmp = str(dhash)+'d'
hs = hashlib.md5(tmp.encode()).hexdigest()
print(hs)

print('f: '+str(mainhash == fhash)+' / dist: '+str(mainhash - fhash))
tmp = str(fhash)+'f'
hs = hashlib.md5(tmp.encode()).hexdigest()
print(hs)
