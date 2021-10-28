from PIL import Image, ImageDraw

images = []

width = 200
center = width // 2
color_1 = (0, 0, 0)
color_2 = (255, 255, 255)
max_radius = int(center * 1.5)
step = 2

for i in range(0, max_radius, step):
    im = Image.new('RGB', (width, width), color_1)
    draw = ImageDraw.Draw(im)
    draw.ellipse((center - i, center - i, center + i, center + i), fill=color_2)
    images.append(im)

for i in range(0, max_radius, step):
    im = Image.new('RGB', (width, width), color_2)
    draw = ImageDraw.Draw(im)
    draw.ellipse((center - i, center - i, center + i, center + i), fill=color_1)
    images.append(im)

count=0
for image in images:
    image.save('./dst/pic/pillow_imagedraw_'+str(count).zfill(3)+'.png')
    count+=1

# 最初のフレームの画像に対してsave()メソッドを使って，残りの画像をリストを引数append_imagesに渡す．
# append_images=imagesだと最初のフレームが2回繰り返されてしまう．
# 引数durationは各フレームの表示時間．単位はms．
images[0].save('./dst/pillow_imagedraw.gif', save_all=True, append_images=images[1:], optimize=False, duration=50, loop=0)