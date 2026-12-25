import cv2,numpy as np
im=cv2.imread('poster.jpg')
def cut(polys,k,ox,oy,name,z,circ=None):
    H,W=im.shape[:2]; q=4; m=np.zeros((H*q,W*q),np.uint8)
    for p in polys: cv2.fillPoly(m,[np.round((np.array(p,float)/k+(ox,oy))*q).astype(int)],255)
    if circ: cv2.circle(m,tuple(int((c/k+o)*q) for c,o in zip(circ[:2],(ox,oy))),int(circ[2]/k*q),255,-1)
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min()//q-3,xs.max()//q+4,ys.min()//q-3,ys.max()//q+4
    a=cv2.resize(cv2.GaussianBlur(m,(0,0),2.2)[y0*q:y1*q,x0*q:x1*q],((x1-x0)*z,(y1-y0)*z),interpolation=cv2.INTER_AREA).astype(float)/255
    a=np.clip((a-.45)/.45,0,1)
    c=cv2.resize(im[y0:y1,x0:x1],None,fx=z,fy=z,interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    c=cv2.bilateralFilter(c,7,10,5); c=np.clip(c+.9*(c-cv2.GaussianBlur(c,(0,0),2.6)),0,255)
    cv2.imwrite(name,np.dstack([c,a*255]).astype(np.uint8)); print(name,c.shape)
B=[(134,245),(139,50),(147,40),(300,35),(405,35),(440,44),(474,68),(477,252),(520,264),(558,277),(565,292),(569,660),(568,1440),(562,1463),(538,1492),(490,1517),(440,1528),(110,1525),(77,1515),(53,1488),(44,1460),(43,740),(40,660),(36,270),(47,257)]
cut([B],3,190,340,'serum.png',3)
J=[(66,592),(78,563),(121,516),(115,465),(138,425),(138,375),(163,337),(222,302),(330,280),(480,274),(600,284),(700,300),(850,590),(876,640),(866,700),(842,800),(827,870),(787,938),(747,973),(700,1007),(600,1037),(480,1049),(360,1042),(260,1012),(207,982),(163,928),(133,860),(103,780),(73,680)]
R=[(650,470),(700,397),(725,390),(780,422),(830,507),(880,514),(960,487),(1048,484),(1058,510),(1058,600),(1030,608),(960,588),(900,577),(1036,690),(985,690),(962,752),(927,690),(870,590),(850,580),(820,575),(652,662),(662,610),(617,570),(690,540),(720,535)]
def ch(p,n=2):
    p=np.array(p,float)
    for _ in range(n): r=np.roll(p,-1,0); p=np.stack([p*.75+r*.25,p*.25+r*.75],1).reshape(-1,2)
    return p
cut([ch(J),R],4,545,590,'jar.png',4,(918,320,257))
