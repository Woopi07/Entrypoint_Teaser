import numpy as np,soundfile as sf,sys
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d as uf, maximum_filter1d as mf
sr=44100; N=int(52.6*sr); a,r=sf.read('t.wav'); assert r==sr
# start, end in the take -> start in the video
G=[(.08,2.75,.3),(3.68,7.3,3.3),(8.4,10.6,7.15),(11.5,15.3,9.2),(15.48,16.76,12.7),(16.83,18.0,13.9),(18.2,19.45,15.2),(19.68,22.3,17.8),(22.42,25.7,23.35),(25.96,29.15,27.95),(29.95,33.8,33.2),(33.95,36.5,37.0),(36.62,39.95,39.6),(40.08,41.9,None),(42.02,45.08,49.0)]
G[13]=(40.08,41.9,float(sys.argv[2])); vo=np.zeros(N); last=0
for i,(s,e,o) in enumerate(G):
  b=a[int((s-.05)*sr):int(e*sr)].copy(); f=600; b[:f]*=np.linspace(0,1,f); b[-2*f:]*=np.linspace(1,0,2*f)
  if i in (3,8): h=int(.7*sr); b[:h]*=np.linspace(1.7,1.3,h); b[h:]*=1.3 # quiet first words
  loud=np.where(np.abs(b)>.03*np.abs(a).max())[0]; k=int((o-.05)*sr); end=(k+loud[-1])/sr; assert o>=last-.02,('overlap',i,last,o); last=end; m=min(len(b),N-k); vo[k:k+m]+=b[:m]; print(i,o,round(end,2))
e=np.sqrt(uf(vo**2,int(.9*sr))+1e-12); act=e>.12*e.max(); tgt=np.sqrt((vo[act]**2).mean()); vo*=uf(np.clip((tgt/np.maximum(e,.12*e.max()))**.6,.6,2.2),int(.4*sr)); vo*=.72/np.abs(vo).max()
talk=(np.sqrt(uf(vo**2,int(.05*sr))+1e-12)>.02).astype(float); talk=uf(mf(talk,int(.6*sr)),int(.15*sr))
fx,r=sf.read(sys.argv[1]); fx=fx.reshape(len(fx),-1); fx=resample_poly(fx,sr,r,axis=0) if r!=sr else fx; fx=np.pad(fx,((0,max(0,N-len(fx))),(0,0)))[:N]; fx*=.6/np.abs(fx).max()*(1-.78*talk)[:,None]
out=fx+vo[:,None]; rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); print('voice %.1f effects %.1f dB'%(rm(vo[talk>.5]),rm(fx[talk>.5])))
sf.write('mix.wav',out/max(1,np.abs(out).max()),sr); sf.write('vo.wav',vo,sr)
