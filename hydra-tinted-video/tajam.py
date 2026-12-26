import torch,torch.nn as nn,torch.nn.functional as F,numpy as np,sys,glob,os,time
from PIL import Image
class N(nn.Module):
    def __init__(s):
        super().__init__(); b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
        for _ in range(32): b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
        b+=[nn.Conv2d(64,48,3,1,1)]; s.body=nn.ModuleList(b)
    def forward(s,x):
        o=x
        for m in s.body:o=m(o)
        return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4,mode='nearest')
torch.set_num_threads(int(sys.argv[1]))
n=N(); n.load_state_dict(torch.load('models/x4v3.pth',map_location='cpu',weights_only=True)['params']); n.eval()
with torch.inference_mode():
  for p in sys.argv[2:]:
    o='up/'+os.path.basename(p)
    if os.path.exists(o): continue
    t=time.time(); a=np.asarray(Image.open(p).convert('RGB'),np.float32)/255
    y=n(torch.from_numpy(a).permute(2,0,1)[None])[0].clamp(0,1).permute(1,2,0).numpy()
    Image.fromarray((y*255).round().astype('uint8')).resize((1080,1974),Image.LANCZOS).save(o,compress_level=1) if 'full' not in os.environ else Image.fromarray((y*255).round().astype('uint8')).save(o)
    print(p,round(time.time()-t,1),flush=True)
