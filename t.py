import base64, json, os, subprocess, sys, pathlib, wave
import numpy as np
from playwright.sync_api import sync_playwright
d = os.path.abspath(sys.argv[2]) if sys.argv[1:2] == ['--audio'] else None
os.chdir(pathlib.Path(__file__).parent)
f = json.load(open('c.json'))
g = f
h = f['logo']
os.makedirs('out/stills', exist_ok=True)

def c(k):
 l = 48000
 n = f['duration']
 o = np.zeros((int(l * n), 2), np.float32)
 q = {}
 for H, I, J in f['sfx']:
  if H not in q:
   O = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'x/{H}.wav', '-f', 'f32le', '-ac', '2', '-ar', str(l), 'pipe:1'], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
   L = np.frombuffer(O, np.float32).reshape(-1, 2)
   V = np.abs(L).max(1)
   W = int(np.argmax(V >= V.max() * (0.2 if H == 'typing_fx' else 0.5)))
   q[H] = (L, min(W, int(0.6 * l)))
  L, W = q[H]
  K = int(I * l) - W
  L = L[max(0, -K):]
  K = max(0, K)
  L = L[:max(0, len(o) - K)]
  o[K:K + len(L)] += L * J

 def j(z, M=1.0):
  N = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
  O = subprocess.run(['ffmpeg', '-v', 'error', '-i', z, '-af', f'{N},atempo={M:.3f}', '-f', 'f32le', '-ac', '2', '-ar', str(l), 'pipe:1'], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
  return np.frombuffer(O, np.float32).reshape(-1, 2)
 r = np.zeros_like(o)
 u = np.ones(len(o), np.float32)
 for H, P, Q in f['voice']:
  z = next((B for B in (f'v/{H}.wav', f'v/{H}.mp3') if os.path.exists(B)), None)
  if not z:
   continue
  L = j(z)
  if not len(L):
   continue
  R = len(L) / l / (Q - P)
  if R > 1:
   L = j(z, min(R, 1.25))
  if len(L) / l > Q - P + 0.15:
   print(f'warning: {H} is {len(L) / l:.2f}s, window is {Q - P:.2f}s')
  K = int(P * l)
  L = L[:max(0, len(o) - K)]
  r[K:K + len(L)] += L * (0.8 / max(np.abs(L).max(), 1e-06))
  u[max(0, K - int(0.08 * l)):K + len(L) + int(0.1 * l)] = 0.5
 v = lambda X: np.convolve(np.pad(X, 6000, mode='edge'), np.ones(12000) / 12000, 'same')[6000:-6000]
 y = v(u)
 o = o * y[:, None] + r
 S, T = (0.46, 0.24)
 z = next((B for B in ('m/m.wav', 'm/m.mp3') if os.path.exists(B)), None)
 if z:
  O = subprocess.run(['ffmpeg', '-v', 'error', '-i', z, '-f', 'f32le', '-ac', '2', '-ar', str(l), 'pipe:1'], capture_output=True, check=True, stdin=subprocess.DEVNULL).stdout
  U = np.frombuffer(O, np.float32).reshape(-1, 2)
  if len(U):
   U = np.tile(U, (len(o) // len(U) + 1, 1))[:len(o)] / max(np.abs(U).max(), 1e-06)
   Y = np.arange(len(o)) / l
   Z = T + (S - T) * np.clip((y - 0.5) * 2, 0, 1)
   o += U * (Z * np.minimum(1, Y / 1.0) * np.clip((n - Y) / 2.5, 0, 1))[:, None]
 o *= np.minimum(1, (n - np.arange(len(o)) / l) / 0.5)[:, None]
 o = np.tanh(o)
 o *= 0.93 / max(np.abs(o).max(), 1e-06)
 A = wave.open(k, 'wb')
 A.setnchannels(2)
 A.setsampwidth(2)
 A.setframerate(l)
 A.writeframes((o * 32767).astype(np.int16).tobytes())
 A.close()
if d:
 c(d)
 sys.exit()
with sync_playwright() as B:
 D = B.chromium.launch(args=['--allow-file-access-from-files'])
 E = D.new_page(viewport={'width': 1920, 'height': 1080})
 F = []
 E.on('pageerror', lambda ad: F.append(str(ad)))
 E.add_init_script(f'window.CONFIG={json.dumps(g)};window.LOGO={json.dumps(h)}')
 E.goto(pathlib.Path('s.html').resolve().as_uri())
 if F:
  sys.exit('\n'.join(F))
 E.evaluate('init()')
 G = lambda Y, aa: base64.b64decode(E.evaluate('async ([t,s])=>{await prepare(t);return frame(t,s)}', [Y, aa]).split(',')[1])
 if '--stills' in sys.argv:
  for L in sys.argv[sys.argv.index('--stills') + 1:]:
   open(f'out/stills/{L}.jpg', 'wb').write(G(float(L), 1))
 else:
  os.makedirs('out/frames', exist_ok=True)
  ab, ac = (int(os.environ.get('PART', 0)), int(os.environ.get('PARTS', 1)))
  for K in range(int(os.environ.get('FROM', 0)) + ab, int(os.environ.get('TO', g['duration'] * g['fps'])), ac):
   open(f'out/frames/{K:05d}.jpg', 'wb').write(G(K / g['fps'], 12 if 3.9 < K / g['fps'] < 4.85 else 3))
 D.close()
if '--stills' not in sys.argv and 'PART' not in os.environ:
 c('out/audio.wav')
 subprocess.run(['ffmpeg', '-nostdin', '-y', '-v', 'error', '-framerate', str(g['fps']), '-i', 'out/frames/%05d.jpg', '-i', 'out/audio.wav', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k', '-t', str(g['duration']), g['output']], check=True)
