import onnxruntime as o,cv2,numpy as np,os
s=o.InferenceSession('rvm.onnx'); os.makedirs('ma',exist_ok=True)
r=[np.zeros((1,1,1,1),np.float32)]*4; d=np.array([.6],np.float32)
for i in range(1,851):
    x=cv2.imread(f'fs/{i:04d}.png')[:,:,::-1].astype(np.float32).transpose(2,0,1)[None]/255
    q=s.run(None,{'src':x,'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':d})
    r=q[2:]; cv2.imwrite(f'ma/{i:04d}.png',(q[1][0,0]*255).astype(np.uint8))
