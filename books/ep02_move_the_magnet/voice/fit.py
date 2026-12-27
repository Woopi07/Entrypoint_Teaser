# fit.py <take.wav> <out.wav> <scene.html>: spreads the sentences over the scenes and writes the word times into CAP
import sys,json,numpy as np,soundfile as sf
new=[.08,.4,.96,1.28,1.68,2.8,2.96,3.28,3.44,4.32,4.64,4.8,6.24,6.36,6.48,6.64,7.728,7.84,8.48,8.64,9.44,9.6,10.8,11.28,11.6,11.76,11.92,12.68,13.04,13.24,13.44,13.68,14.64,14.88,15.2,15.52,15.8,16.44,16.6,16.72,17.88,18,18.24,18.48,18.64,19.16,19.84,20,20.16,20.32,20.48,20.68,21.493,21.6,21.84,22.24,22.4,22.64,23.36,23.72,23.96,24.48,24.8,24.96,25.68,26.08,26.36,27,27.2,27.36,28.24,28.8,29.08,29.28,29.76,29.92,30.08,30.64,31.36,31.56,31.88,32.12,32.4,33.44,33.68,34.04,34.32,34.72]
G=[(.08,.35),(2.8,3.0),(4.32,4.6),(6.24,6.75),(7.728,8.3),(10.8,11.5),(14.64,15.5),(16.44,17.5),(17.88,19.3),(19.84,21.7),(21.493,23.8),(23.36,26.1),(25.68,28.8),(28.24,31.8),(31.36,35.4),(33.44,37.8)]
C=['YOUR *PHONE* IS|*BEATING* *YOU.*',"NOT BECAUSE|YOU'RE *WEAK.*","BECAUSE|IT'S *CLOSE.*",'LOOK AT|YOUR *ROOM.*','THE *PHONE.*','THE *SNACKS.*','THE *TV.*','EVERY ONE|IS A *CUE,*','PULLING ON YOU|*ALL* *DAY.*',"SO DON'T|FIGHT THE *PULL.*",'MOVE THE|*MAGNET.*','PUT THE *PHONE*|IN *ANOTHER* *ROOM.*','PUT A *BOOK*|ON YOUR *PILLOW.*','PUT YOUR *SHOES*|BY THE *DOOR.*','MAKE GOOD HABITS|*EASY* TO *SEE.*','MAKE BAD HABITS|*HARD* TO *REACH.*','NOW, THE|*RIGHT* *CHOICE*','IS THE|*CLOSEST* ONE.',"YOU DON'T NEED|MORE *WILLPOWER.*",'YOU NEED A|*BETTER* *ROOM.*']
a,sr=sf.read(sys.argv[1]); assert sr==44100; N=41*sr; h=441; e=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); th=.03*e.max(); cut=[0]
for g,_ in G[1:]:
  prev=max(x for x in new if x<g-.01); z=[k for k in range(int((prev+.2)*100),int((g+.1)*100)) if e[k]<th]; assert z,('no silence before',g); cut.append((z[-1]-1)/100)
cut.append(len(a)/sr); out=np.zeros(N); ends=[]
for i,(g,o) in enumerate(G):
  b=a[int(cut[i]*sr):int(cut[i+1]*sr)].copy(); f=200; b[:f]*=np.linspace(0,1,f); b[-f:]*=np.linspace(1,0,f); s=max(0,int((cut[i]+o-g)*sr)); m=min(len(b),N-s); out[s:s+m]+=b[:m]
  loud=np.where(np.abs(b)>.03*np.abs(a).max())[0]; ends.append((s+loud[-1])/sr)
for i in range(len(G)-1): assert ends[i]<G[i+1][1]+.02,('overlap',i,ends[i],G[i+1])
sf.write(sys.argv[2],out,sr); T=[round(x+[o-g for g,o in G if g<=x+1e-6][-1],2) for x in new]; n=[len(c.replace('|',' ').split()) for c in C]; assert sum(n)==len(T),(sum(n),len(T))
k=0; W=[]
for m in n: W.append(T[k:k+m]); k+=m
R=[json.dumps([c,w,round(min(W[i+1][0]-.03 if i+1<len(W) else 40.05,w[-1]+1.3),2)]) for i,(c,w) in enumerate(zip(C,W))]
s=open(sys.argv[3]).read(); i=s.index('const CAP = ['); j=s.index(']];',i)+3; open(sys.argv[3],'w').write(s[:i]+'const CAP = [\n  '+',\n  '.join(R)[:-0 or None]+'];'+s[j:]); print('last word ends %.2f'%ends[-1],'words',len(T))
