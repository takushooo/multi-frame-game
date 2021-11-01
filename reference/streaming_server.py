from socket import *
import io
from PIL import Image
import readchar

##################
# 送信側プログラム#
##################

# 送信側アドレスの設定
# 送信側IP
SrcIP = "127.0.0.1"
# 送信側ポート番号
SrcPort = 11111
# 送信側アドレスをtupleに格納
SrcAddr = (SrcIP, SrcPort)

# 受信側アドレスの設定
# 受信側IP
DstIP = "127.0.0.5"
# 受信側ポート番号
DstPort = 22222
# 受信側アドレスをtupleに格納
DstAddr = (DstIP, DstPort)

# ソケット作成
udpClntSock = socket(AF_INET, SOCK_DGRAM)
# 送信側アドレスでソケットを設定
udpClntSock.bind(SrcAddr)

# 送信データの作成
while True:
    c = readchar.readkey()
    if c == 'q':
        break
    elif c== 's':
        img = Image.open('./src.png')
        with io.BytesIO() as output:
            img.save(output, format="PNG")
            contents = output.getvalue()#バイナリ取得
            print(contents)#表示
            tmpimg2 = Image.open(io.BytesIO(contents))#バイナリから画像に変換
            udpClntSock.sendto(contents, DstAddr)
    else:
        pass