import sys;from PIL import Image
w=int(sys.argv[2]);c=int(sys.argv[3]);I=[Image.open(f) for f in sys.argv[4:]];h=int(I[0].height*w/I[0].width)
o=Image.new('RGB',(c*(w+6),(len(I)+c-1)//c*(h+6)),'white')
for i,m in enumerate(I): o.paste(m.convert('RGB').resize((w,h)),(i%c*(w+6),i//c*(h+6)))
o.save(sys.argv[1])
