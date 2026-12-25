import pymupdf as f,sys,glob,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
g=f.open(glob.glob(sys.argv[1]+'/*iqc5jn.pdf')[0])[6]
def clip(b):
    p=g.get_pixmap(clip=f.Rect(b),matrix=f.Matrix(8,8)); return Image.frombytes('RGB',(p.width,p.height),p.samples)
C=Image.new('RGBA',(200*4,480*4)); sh=Image.new('RGBA',C.size); d=ImageDraw.Draw(C); e=ImageDraw.Draw(sh)
def disc(b,cy,D=136):
    im=clip(b).resize((D*4,D*4),3); R=(D//2+3)*4; X,Y=400,cy*4
    d.ellipse((X-R,Y-R,X+R,Y+R),fill='white'); e.ellipse((X-R,Y-R+10,X+R,Y+R+10),fill=(0,0,0,150))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).ellipse((4,4,D*4-4,D*4-4),fill=255); C.paste(im,(X-D*2,Y-D*2),m)
disc((144.5,197,218.5,273.5),90); 
b=(128,387,231,418); w=156*4; im=clip(b).resize((w,int(w*31/103)),3); X,Y=400,212*4
for D,o,c in((e,10,(0,0,0,150)),(d,0,'white')): D.rounded_rectangle((X-90*4,Y-36*4+o,X+90*4,Y+36*4+o),14*4,fill=c)
C.paste(im,(X-w//2,Y-im.height//2)); disc((135.5,277,225.5,367),352)
o=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)),C).resize((200,480),3); o.save('logos.png')
