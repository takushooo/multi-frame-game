from PIL import Image
import imagehash

mainhash = imagehash.dhash(Image.open('main.png'))
shash = imagehash.dhash(Image.open('sub0s.png'))
dhash = imagehash.dhash(Image.open('sub0d.png'))
fhash = imagehash.dhash(Image.open('sub0f.png'))

print('main:')
print(mainhash)
print('s: '+str(mainhash == shash)+' / dist: '+str(mainhash - shash))
print(shash)
print('d: '+str(mainhash == dhash)+' / dist: '+str(mainhash - dhash))
print(dhash)
print('f: '+str(mainhash == fhash)+' / dist: '+str(mainhash - fhash))
print(fhash)
