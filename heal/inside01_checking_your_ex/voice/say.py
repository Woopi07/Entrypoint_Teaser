import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=Kokoro('m/k.onnx','m/v.bin')
L=[("Just one look...",.85),("Your brain builds roads, to what feels good.",.9),("One photo can wake the craving.",.88),("It wants more, not answers.",.86),("So you look again... and again.",.84),("Every time you don't look, the road can get quieter.",.9),("And new roads can grow.",.85),("Same photo. Smaller pull.",.85),("Tonight, you rest.",.8)]
for v in sys.argv[1:]:
  for i,(t,s) in enumerate(L):
    a,sr=K.create(t,voice=v,speed=s,lang='en-us'); n=np.where(np.abs(a)>.008)[0]; a=a[max(0,n[0]-int(.03*sr)):n[-1]+int(.12*sr)]; sf.write(f'{v}_{i}.wav',a,sr)
