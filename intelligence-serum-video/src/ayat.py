B=[('Niacinamide','Bantu kulit nampak','lebih sekata'),('Probiotik','Bantu sokong','skin barrier'),('Vitamin C','Bantu kulit nampak','berseri'),('Ekstrak Tangerin','Sumber antioksidan','semula jadi'),('Prebiotik','Bantu keseimbangan','kulit')]
# (mula, tamat, tag, baris putih, baris emas, indeks bahan)
Y={'s':[(.1,3.3,'KHAS UNTUK MAK-MAK','Kulit kering, kusam,','nampak berjeragat?',None),(3.3,6.4,'BIASA JADI, KAN?','Sibuk urus semua orang,','kulit sendiri terabai',None),(6.4,9.4,'INTELLIGENCE SERUM','5 bahan utama','dalam 1 botol',None)]
 +[(9.4+2.6*i,12+2.6*i,b[0],b[1],b[2],i) for i,b in enumerate(B)]+[(22.4,25.2,'CARA GUNA','Sapu selepas essence','Kena konsisten, ya',None),(25.2,28.4,'UNTUK MAK-MAK','Jaga keluarga,','jaga kulit sendiri juga',None)],
'b':[(.1,2.9,'KHAS UNTUK MAK-MAK','Kulit kering, kusam,','nampak berjeragat?',None),(2.9,5.2,'INTELLIGENCE SERUM','5 bahan utama','dalam 1 botol',None)]
 +[(5.2+1.45*i,6.65+1.45*i,b[0],b[1],b[2],i) for i,b in enumerate(B)]+[(12.45,15,'UNTUK MAK-MAK','Jaga keluarga,','jaga kulit sendiri juga',None)]}
CTA={'s':25.7,'b':12.8}
def vtt(v,T):
    f=lambda t:f'00:00:{min(t,T):06.3f}'
    return 'WEBVTT\n\n'+'\n'.join(f'{f(a)} --> {f(b)}\n'+(f'{g}: {x.lower() if 0 else x} {y}' if i is not None else f'{x} {y}')+'\n' for a,b,g,x,y,i in Y[v])
