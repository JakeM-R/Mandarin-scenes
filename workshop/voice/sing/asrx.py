from wl import *
from faster_whisper import WhisperModel
from pypinyin import lazy_pinyin
import librosa
W=WhisperModel(os.environ.get('W','medium'),device='cpu',compute_type='int8',cpu_threads=2);py=lambda t:lazy_pinyin(re.sub(r'[^\u4e00-\u9fff]','',t))
for f in sys.argv[1:]:
    x=rd(f,16000);h=''.join(s.text for s in W.transcribe(np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]),language='zh',beam_size=5,condition_on_previous_text=False)[0]);print(os.path.basename(f),h,' '.join(py(h)),flush=True)
