import json,subprocess,sys,importlib,numpy as np
sys.path.insert(0,'.')
from faster_whisper import WhisperModel
v=sys.argv[1]; m=WhisperModel('small.en',device='cpu',compute_type='int8')
tm=json.load(open(f'timing_{v}.json')); V=importlib.import_module('videos.'+v); S={k:ss for k,t,ss in V.SCENES}
d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'out/{v}_final.mp4'],capture_output=True,text=True).stdout)
print('duration',round(d,1),'plan',tm['total'])
import random; random.seed(1)
pairs=[(k,i) for k,t,ss in V.SCENES for i,s in enumerate(ss) if ss and not s.startswith('<<')]
for k,i in random.sample(pairs,5):
    t=tm['cues'][k][i]
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-t','2.5','-i',f'out/{v}_final.mp4','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,'f4').copy()
    h=' '.join(s.text.strip() for s in m.transcribe(a,language='en')[0])
    print(f'{k}:{i} @{t:.1f}  script "{" ".join(S[k][i].split()[:4])}"  heard "{h[:40]}"')
out=subprocess.run(['ffmpeg','-i',f'out/{v}_final.mp4','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
print([l.strip() for l in out.splitlines() if l.strip().startswith('I:')][-1])
blk=subprocess.run(['ffmpeg','-i',f'out/{v}_final.mp4','-vf','blackdetect=d=0.5:pix_th=0.1','-an','-f','null','-'],capture_output=True,text=True).stderr.count('black_start')
print('black segments',blk)
