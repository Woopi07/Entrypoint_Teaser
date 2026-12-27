# mix.py <voice.wav> <effects.wav> <out.wav>: voice already placed by fit.py; evens the voice level, ducks the effects while it talks
import sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d as uf, maximum_filter1d as mf
sr=44100; N=41*sr; a,r=sf.read(sys.argv[1]); assert r==sr; vo=np.zeros(N); n=0; a=a[:N-n]; vo[n:n+len(a)]=a
e=np.sqrt(uf(vo**2,int(.9*sr))+1e-12); act=e>.12*e.max(); tgt=np.sqrt((vo[act]**2).mean()); vo*=uf(np.clip((tgt/np.maximum(e,.12*e.max()))**.6,.6,2.2),int(.4*sr))
vo*=.72/np.abs(vo).max(); talk=(np.sqrt(uf(vo**2,int(.05*sr))+1e-12)>.02).astype(float); talk=uf(mf(talk,int(.35*sr)),int(.15*sr))
fx,r=sf.read(sys.argv[2]); fx=fx.mean(1); fx=resample_poly(fx,sr,r) if r!=sr else fx; fx=np.pad(fx,(0,max(0,N-len(fx))))[:N]; fx*=.6/np.abs(fx).max()*(1-.6*talk)
rm=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); print('voice %.1f effects %.1f dB'%(rm(vo[talk>.5]),rm(fx[talk>.5])),'peak %.2f'%np.abs(vo+fx).max()); sf.write(sys.argv[3],np.clip(vo+fx,-1,1),sr)
