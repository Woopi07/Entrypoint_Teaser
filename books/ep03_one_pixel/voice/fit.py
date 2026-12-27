# fit.py <take.wav> <out.wav> <scene.html>: spreads the sentences over the scenes and writes the word times into CAP
import sys,json,numpy as np,soundfile as sf
new=[0.24, 0.48, 0.64, 1.04, 1.76, 2.16, 3.32, 3.52, 4, 4.12, 4.24, 5.28, 5.6, 6.08, 6.4, 7.36, 7.64, 7.76, 8.64, 8.96, 9.28, 10.24, 10.64, 11.04, 11.2, 12.16, 12.4, 13.2, 13.32, 13.68, 14.04, 14.64, 14.8, 15.12, 15.44, 15.88, 16.72, 16.88, 17.2, 17.44, 18.32, 18.72, 19.04, 19.92, 20.12, 20.24, 20.48, 21.36, 21.72, 22.32, 22.64, 22.96, 23.36, 23.8, 23.92, 24.96, 25.2, 25.68, 26.16, 27.04, 27.28, 27.92, 28.32, 28.48, 28.8, 29.44, 29.68, 30.4, 30.72, 31.08, 31.76, 32.04, 32.36, 32.56, 33.44, 33.6, 33.84, 34.4, 34.52, 34.8, 35.067, 35.68, 36.4, 36.56, 36.72, 36.88, 37.28] # word starts in the raw take (Ryan)
G=[(new[i],o) for i,o in [[0, 0.35], [6, 3.4], [11, 5.7], [15, 7.9], [21, 11], [27, 14.1], [31, 15.7], [36, 17.9], [43, 21.3], [49, 23.9], [55, 26.7], [59, 28.9], [65, 31.5], [70, 33.9], [74, 35.7], [81, 38.1]]] # sentence: first word, start in the video
C=["YOU ARE BEING|*DRAWN* *RIGHT* *NOW.*", "ONE *PIXEL*|AT A TIME.", "EVERY *CHOICE*|ADDS *ONE.*", "SKIP THE|*WORKOUT.*", "ONE *DARK*|*PIXEL.*", "SCROLL UNTIL|*TWO* *A.M.*", "ONE *MORE.*", "YOU WON'T|NOTICE *TODAY.*", "BUT THE *PICTURE*|IS *CHANGING.*", "SO READ|*ONE* *PAGE.*", "ONE *GOLD*|*PIXEL.*", "TAKE A|SHORT *WALK.*", "ONE *MORE.*", "KEEP ONE SMALL|*PROMISE*", "TO *YOURSELF.*", "ONE PIXEL|CHANGES *NOTHING.*", "A *THOUSAND*", "CHANGE WHO|*YOU* *SEE.*", "*BAD* *DAY?*", "THAT'S *ONE*|PIXEL.", "JUST DON'T|MISS *TWICE.*", "SO DON'T ASK,", "WHAT DO|I *WANT?*", "ASK, *WHO* AM I|*DRAWING* *TODAY?*"]
a,sr=sf.read(sys.argv[1]); assert sr==44100; N=42*sr; h=441; e=np.array([np.sqrt((a[k:k+h]**2).mean()) for k in range(0,len(a)-h,h)]); th=.03*e.max(); cut=[0]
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
R=[json.dumps([c,w,round(min(W[i+1][0]-.03 if i+1<len(W) else 40.95,w[-1]+1.3),2)]) for i,(c,w) in enumerate(zip(C,W))]
s=open(sys.argv[3]).read(); i=s.index('const CAP = ['); j=s.index(']];',i)+3; open(sys.argv[3],'w').write(s[:i]+'const CAP = [\n  '+',\n  '.join(R)[:-0 or None]+'];'+s[j:]); print('last word ends %.2f'%ends[-1],'words',len(T))
