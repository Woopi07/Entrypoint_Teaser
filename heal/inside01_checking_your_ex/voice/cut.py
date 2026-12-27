import numpy as np,soundfile as sf
from scipy.signal import resample_poly
# (last word start of line i, first word start of line i+1) from ElevenLabs word timings
G={1:[(.96,2.8),(5.6,7.12),(8.8,10.16),(11.68,13.28),(15.04,16.48),(19.12,20.52),(21.68,22.8),(24.56,26.24)],
   2:[(.96,2.72),(5.52,7.12),(8.72,10.16),(11.76,13.36),(15.12,16.56),(19.28,20.64),(21.76,23.08),(24.72,25.92)]}
for n,g in G.items():
  a,sr=sf.read(f'el/p{n}.wav',dtype='float32'); h=441; e=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); th=.02*e.max(); cuts=[0]
  for x,y in g:
    r=range(int((x+.1)*100),int((y+.15)*100)); best=(0,0); s=None
    for k in list(r)+[None]:
      if k is not None and e[k]<th: s=k if s is None else s
      elif s is not None:
        z=(k if k is not None else r[-1])-s; best=max(best,(z,s)); s=None
    print(n,'silence %.2fs'%(best[0]/100),end=' '); cuts.append((best[1]+best[0]/2)/100)
  print(); cuts.append(len(a)/sr)
  for i in range(9):
    b=a[int(cuts[i]*sr):int(cuts[i+1]*sr)]; w=np.where(np.abs(b)>.012*np.abs(a).max())[0]; b=b[max(0,w[0]-int(.03*sr)):w[-1]+int(.12*sr)]
    sf.write(f'el/p{n}_{i}.wav',b,sr); sf.write(f'pres{n}_{i}.wav',resample_poly(b,80,147),24000)
