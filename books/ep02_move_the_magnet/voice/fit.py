# fit.py <take.wav> <out.wav> <scene.html> <jessica|ryan>: spreads the sentences over the scenes and writes the word times into CAP
import sys,json,numpy as np,soundfile as sf
WORDS={"jessica":[0.08, 0.4, 0.96, 1.28, 1.68, 2.8, 2.96, 3.28, 3.44, 4.32, 4.64, 4.8, 6.24, 6.36, 6.48, 6.64, 7.728, 7.84, 8.48, 8.64, 9.44, 9.6, 10.8, 11.28, 11.6, 11.76, 11.92, 12.68, 13.04, 13.24, 13.44, 13.68, 14.64, 14.88, 15.2, 15.52, 15.8, 16.44, 16.6, 16.72, 17.88, 18, 18.24, 18.48, 18.64, 19.16, 19.84, 20, 20.16, 20.32, 20.48, 20.68, 21.493, 21.6, 21.84, 22.24, 22.4, 22.64, 23.36, 23.72, 23.96, 24.48, 24.8, 24.96, 25.68, 26.08, 26.36, 27, 27.2, 27.36, 28.24, 28.8, 29.08, 29.28, 29.76, 29.92, 30.08, 30.64, 31.36, 31.56, 31.88, 32.12, 32.4, 33.44, 33.68, 34.04, 34.32, 34.72],
 "ryan":[0.16, 0.48, 0.96, 1.32, 1.76, 2.72, 3.04, 3.24, 3.6, 4.3, 4.64, 5.08, 6.08, 6.28, 6.4, 6.56, 7.493, 7.6, 8.293, 8.4, 9.16, 9.28, 10.24, 10.72, 11.04, 11.2, 11.36, 12.08, 12.48, 12.64, 13, 13.2, 14.08, 14.24, 14.56, 14.84, 14.96, 15.68, 16, 16.24, 17.04, 17.2, 17.52, 17.76, 18.04, 18.4, 19.04, 19.2, 19.36, 19.6, 19.76, 19.92, 20.64, 20.8, 21.04, 21.44, 21.6, 21.84, 22.56, 22.92, 23.16, 23.6, 23.92, 24.08, 24.72, 25.08, 25.28, 25.84, 26.16, 26.32, 27.12, 27.707, 27.84, 28.08, 28.64, 28.8, 29.12, 29.44, 30.16, 30.24, 30.48, 30.72, 31.08, 32.08, 32.24, 32.64, 32.88, 33.24]} # word starts in each raw take
new=WORDS[sys.argv[4]]
G=[(new[i],o) for i,o in [[0, 0.35], [5, 3.0], [9, 4.6], [12, 6.75], [16, 8.3], [22, 11.5], [32, 15.5], [37, 17.5], [40, 19.3], [46, 21.7], [52, 23.8], [58, 26.1], [64, 28.8], [70, 31.8], [78, 35.4], [83, 37.8]]] # sentence: first word, start in the video
C=['YOUR *PHONE* IS|*BEATING* *YOU.*',"NOT BECAUSE|YOU'RE *WEAK.*","BECAUSE|IT'S *CLOSE.*",'LOOK AT|YOUR *ROOM.*','THE *PHONE.*','THE *SNACKS.*','THE *TV.*','EVERY ONE|IS A *CUE,*','PULLING ON YOU|*ALL* *DAY.*',"SO DON'T|FIGHT THE *PULL.*",'MOVE THE|*MAGNET.*','PUT THE *PHONE*|IN *ANOTHER* *ROOM.*','PUT A *BOOK*|ON YOUR *PILLOW.*','PUT YOUR *SHOES*|BY THE *DOOR.*','MAKE GOOD HABITS|*EASY* TO *SEE.*','MAKE BAD HABITS|*HARD* TO *REACH.*','NOW, THE|*RIGHT* *CHOICE*','IS THE|*CLOSEST* ONE.',"YOU DON'T NEED|MORE *WILLPOWER.*",'YOU NEED A|*BETTER* *ROOM.*']
a,sr=sf.read(sys.argv[1]); assert sr==44100; N=41*sr; h=441; e=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); th=.03*e.max(); cut=[0]
for g,_ in G[1:]:
  prev=max(x for x in new if x<g-.01); z=[k for k in range(int((prev+.2)*100),int((g+.1)*100)) if e[k]<th]; assert z,('no silence before',g); r=max(np.split(z,np.where(np.diff(z)>1)[0]+1),key=len); cut.append((r[-1]-1)/100) # end of the longest silence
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
