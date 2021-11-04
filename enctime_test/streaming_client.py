from socket import *
import io
from PIL import Image
import time

##################
# 受信側プログラム#
##################

# 受信側アドレスの設定
# 受信側IP
SrcIP = "127.0.0.5"
# 受信側ポート番号
SrcPort = 22222
# 受信側アドレスをtupleに格納
SrcAddr = (SrcIP, SrcPort)
# バッファサイズ指定
BUFSIZE = 1024

# ソケット作成
udpServSock = socket(AF_INET, SOCK_DGRAM)
# 受信側アドレスでソケットを設定
udpServSock.bind(SrcAddr)

# While文を使用して常に受信待ちのループを実行
while True:
    # ソケットにデータを受信した場合の処理
    # 受信データを変数に設定
    data, addr = udpServSock.recvfrom(BUFSIZE)
    # 受信データと送信アドレスを出力
    with io.BytesIO() as output:
        start=time.time()
        tmpimg = Image.open(io.BytesIO(data))#バイナリから画像に変換
        tmpimg.save('recv.png')
        end=time.time()
        print(end-start)
        print('received!')