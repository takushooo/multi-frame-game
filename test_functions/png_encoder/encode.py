import base64
import hashlib
import time

#Base64でエンコードする画像のパス
target_file=r"original.png"
#エンコードした画像の保存先パス
encode_file=r"encode.txt"

start_time = time.perf_counter()
with open(target_file, 'rb') as f:
    data = f.read()
#Base64で画像をエンコード
encode=base64.b64encode(data)
with open(encode_file,"wb") as f:
    f.write(encode)

tmp = str(encode)+'d'
hs = hashlib.md5(tmp.encode()).hexdigest()
print(hs)

end_time = time.perf_counter()
elapsed_time = end_time - start_time
print(elapsed_time)