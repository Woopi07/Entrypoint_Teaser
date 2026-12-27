import sys,json,glob,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
import sherpa_onnx
T=["just one look","your brain builds roads to what feels good","one photo can wake the craving","it wants more not answers","so you look again and again","every time you don't look the road can get quieter","and new roads can grow","same photo smaller pull","tonight you rest"]
b='w/sherpa-onnx-whisper-base.en/base.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=b+'encoder.int8.onnx',decoder=b+'decoder.int8.onnx',tokens=b+'tokens.txt',num_threads=4)
out={}
for v in sys.argv[1:]:
  out[v]=[]
  for i,t in enumerate(T):
    a,sr=sf.read(f'{v}_{i}.wav',dtype='float32'); x=resample_poly(a,2,3).astype('float32'); s=R.create_stream(); s.accept_waveform(16000,np.concatenate([np.zeros(4800,'float32'),x,np.zeros(8000,'float32')])); R.decode_stream(s); heard=s.result.text.strip(); norm=re.sub(r"[^a-z' ]"," ",heard.lower()).split()
    d=Decoder(samprate=16000,lm=None); d.set_align_text(t); d.start_utt(); d.process_raw((x*32767).astype('int16').tobytes(),full_utt=True); d.end_utt(); w=[(re.sub(r'\(\d\)','',g.word),round(g.start_frame/100,2),round((g.end_frame+1)/100,2)) for g in d.seg() if g.word[0] not in '<[+(']
    out[v].append([round(len(a)/sr,2),w]); print(v,i,'OK ' if norm==t.split() else 'DIFF',repr(heard),round(len(a)/sr,2),w if [q[0] for q in w]==t.split() else ('ALIGNBAD',w))
json.dump(out,open('al.json','w'))
