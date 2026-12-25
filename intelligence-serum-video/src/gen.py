import torch,time,sys,json,gc,os
from diffusers import StableDiffusionXLPipeline,UNet2DConditionModel,AutoencoderKL,EulerDiscreteScheduler
from transformers import CLIPTextModel,CLIPTextModelWithProjection
from safetensors.torch import load_file
S='/tmp/claude-0/s/822071359571/scratchpad/'; M=S+'m/'
torch.set_num_threads(4); D=torch.bfloat16
jobs=json.load(open(sys.argv[1]))
from transformers import CLIPTokenizer
te=CLIPTextModel.from_pretrained(M+'text_encoder',variant='fp16',torch_dtype=D); te2=CLIPTextModelWithProjection.from_pretrained(M+'text_encoder_2',variant='fp16',torch_dtype=D)
vae=AutoencoderKL.from_pretrained(M+'vae',torch_dtype=D)
with torch.device('meta'): un=UNet2DConditionModel.from_config(M+'unet')
sd=load_file(M+'light.safetensors'); un.load_state_dict({k:v.to(D) for k,v in sd.items()},assign=True); del sd; gc.collect()
sch=EulerDiscreteScheduler.from_pretrained(M+'scheduler',timestep_spacing='trailing')
p=StableDiffusionXLPipeline(vae,te,te2,CLIPTokenizer.from_pretrained(M+'tokenizer'),CLIPTokenizer.from_pretrained(M+'tokenizer_2'),un,sch)
p.set_progress_bar_config(disable=True); vae.enable_tiling() if False else None
for n,w,h,seed,pr in jobs:
    t=time.time()
    with torch.inference_mode(): im=p(pr,num_inference_steps=4,guidance_scale=0,width=w,height=h,generator=torch.Generator().manual_seed(seed)).images[0]
    im.save(S+f'g/{n}_{seed}.png'); print(n,seed,round(time.time()-t),'s',flush=True)
