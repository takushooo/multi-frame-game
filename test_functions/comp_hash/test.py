from PIL import Image
import imagehash

mainhash = imagehash.dhash(Image.open('main.png'))
shash = imagehash.dhash(Image.open('sub0s.png'))
dhash = imagehash.dhash(Image.open('sub0d.png'))
fhash = imagehash.dhash(Image.open('sub0f.png'))

print('main:')
print(hash(str(mainhash)+'d'))
print('s: '+str(mainhash == shash)+' / dist: '+str(mainhash - shash))
print(hash(str(shash)+'s'))
print('d: '+str(mainhash == dhash)+' / dist: '+str(mainhash - dhash))
print(hash(str(dhash)+'d'))
print('f: '+str(mainhash == fhash)+' / dist: '+str(mainhash - fhash))
print(hash(str(fhash)+'f'))