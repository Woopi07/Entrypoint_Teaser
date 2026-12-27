# mix.py <line wav pattern with %d> <vo.json [[start,dur]..]> <effects.wav> <out.wav>: levels each line, ducks the effects under it
import sys,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
pat,vj,fxp,out=sys.argv[1:]; V=json.load(open(vj)); sr=44100; N=45*sr; vo=np.zeros(N); rms=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9)
for i,(t,d) in enumerate(V):
  a,r=sf.read(pat%i); assert r==sr; f=int(.012*sr); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f)
  a*=10**(((-21.5 if i in(0,len(V)-1) else -20)-rms(a))/20); n=int(t*sr); vo[n:n+len(a)]+=a
vo*=.72/np.abs(vo).max(); fx,r=sf.read(fxp); fx=fx if fx.ndim==1 else fx.mean(1); fx=resample_poly(fx,sr,r) if r!=sr else fx; fx=np.pad(fx,(0,max(0,N-len(fx))))[:N]; fx*=.55/np.abs(fx).max()
env=np.ones(N); x=np.arange(N)/sr
for t,d in V: env=np.minimum(env,1-.72*np.clip((x-(t-.15))/.15,0,1)*np.clip((t+d+.3-x)/.3,0,1))
fx*=env
for t,d in V:
  q=slice(int(t*sr),int((t+d)*sr)); print(t,'voice %.1f dB  effects %.1f dB'%(rms(vo[q]),rms(fx[q])))
print('peak',np.abs(vo+fx).max()); sf.write(out,np.clip(vo+fx,-1,1),sr)
