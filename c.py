import asyncio, json, os, shutil, mimetypes, threading
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from playwright.async_api import async_playwright
o = os.path.dirname(os.path.abspath(__file__))
os.chdir(o)
u = os.path.join(o, 'static')
v = '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Titan</title><link rel="stylesheet" href="/app.css"></head><body><div id="root"></div><script src="/app.js" defer></script><script src="/extras.js" defer></script></body></html>'
w = 'a1b2c3d4e5f6'

def g(G, I, J, K, L, M):
 return {'type': 'tool', 'id': G, 'kind': I, 'label': J, 'title': J, 'arg': K, 'preview': '', 'status': 'ok', 'out': L, 'secs': M}
x = [{'role': 'user', 'text': 'Build a landing page for my coffee shop', 'id': 'u1'}, {'role': 'assistant', 'id': 'a1', 'status': 'done', 'model': 'glm-5.2', 'blocks': [{'type': 'think', 'text': 'Plan the page, then build it.', 'secs': 2}, g('t1', 'search', 'Searched the web', 'coffee shop landing page', '5 results', 1.2), g('t2', 'skill', 'Loaded skill: frontend-design', 'frontend-design', 'ok', 0.1), g('t3', 'write', 'Created index.html', 'site/index.html', 'ok', 0.8), g('t4', 'mcp', 'Playwright Browser: screenshot', 'index.html', 'ok', 2.1), {'type': 'text', 'text': 'Your landing page is ready. It has a hero, the menu, opening hours and a map section.'}], 'files': [{'path': 'site/index.html', 'action': 'created'}, {'path': 'site/style.css', 'action': 'created'}]}]
y = list(x)
for N, (Z, aa) in enumerate([('Add an online order button', 'Done. The order button sits in the hero and links to the menu section.'), ('Make the colors warmer', 'I switched the palette to warm browns and cream, and softened the shadows.'), ('Add opening hours', 'Opening hours are now listed under the menu, with today highlighted.'), ('Can you check it on mobile?', 'I checked it at phone width. The menu cards stack and the buttons stay easy to tap.')]):
 y += [{'role': 'user', 'text': Z, 'id': f'u{N + 2}'}, {'role': 'assistant', 'id': f'a{N + 2}', 'status': 'done', 'model': 'glm-5.2', 'blocks': [{'type': 'text', 'text': aa}]}]
z = [{'id': w, 'title': 'Coffee shop landing page', 'pinned': True, 'project': 'Coffee', 'updated': 1}, {'id': 'b' * 12, 'title': 'Fix login bug', 'project': '', 'updated': 1}, {'id': 'c' * 12, 'title': 'Summarize research notes', 'project': '', 'updated': 1}, {'id': 'd' * 12, 'title': 'Analyze sales CSV', 'project': '', 'updated': 1}]
A = [{'name': 'glm-5.2', 'provider': 'Cloudflare', 'default': True, 'effort': ['low', 'medium', 'high']}, {'name': 'glm-4.7-flash', 'provider': 'Cloudflare'}, {'name': 'qwen3.6-35b', 'provider': 'OpenRouter'}, {'name': 'llama3.3', 'provider': 'Ollama (local)'}, {'name': 'deepseek-chat', 'provider': 'DeepSeek'}]
B = [('playwright', 'Playwright Browser', 23), ('github', 'GitHub', 26), ('filesystem', 'Filesystem', 14), ('fetch', 'Fetch', 1), ('context7', 'Context7 Docs', 2), ('memory', 'Knowledge Graph Memory', 9)]

def h(O, C):
 if O == '/api/auth/state':
  return {'authed': True, 'admin': True, 'email': 'you@titan.local', 'name': 'You'}
 if O == '/api/app/boot':
  return {'engine': {'ready': True, 'state': 'ready'}, 'models': A, 'local': [], 'projects': [{'name': 'Coffee'}, {'name': 'Website'}], 'running': [], 'default_model': 'glm-5.2', 'link': {}, 'ui_glass': False}
 if O == '/api/chats':
  return z
 if O.startswith('/api/chats/'):
  return {'id': w, 'title': 'Coffee shop landing page', 'project': 'Coffee', 'model': 'glm-5.2', 'messages': y if C == 8798 else x, 'run': {'active': False}, 'auto_approve': False, 'thinking': True, 'effort': 'medium', 'skills': []}
 if O == '/api/mcp-live':
  return {'ready': True, 'tools': [{'name': f'{aK}__t{G}', 'server': aK} for aK, aI, aw in B for G in range(aw)], 'servers': [{'id': aK, 'name': aI, 'state': 'ready', 'status': 'ready', 'tools': aw, 'enabled': True} for aK, aI, aw in B]}
 if O == '/api/mcp':
  return {'servers': [{'id': aK, 'name': aI, 'enabled': True, 'state': 'ready', 'status': 'ready', 'tools': aw, 'type': 'stdio', 'command': 'npx', 'args': []} for aK, aI, aw in B], 'catalog': [{'id': aK, 'name': aI, 'description': ''} for aK, aI, aw in B]}
 if O == '/api/skills':
  return [{'name': aI, 'description': az} for aI, az in [('frontend-design', 'Design distinctive web interfaces'), ('debugging', 'Find and fix bugs'), ('deep-research', 'Research across many sources'), ('data-analysis', 'Analyze datasets')]]
 if O == '/api/files':
  return {'files': [{'path': 'site/index.html', 'size': 4200, 'type': 'file'}, {'path': 'site/style.css', 'size': 1800, 'type': 'file'}, {'path': 'site/menu.json', 'size': 600, 'type': 'file'}], 'tree': []}
 if O == '/api/prefs':
  return {}
 if O == '/api/features/roll':
  return {'show': False}
 return {}

class l(BaseHTTPRequestHandler):

 def log_message(ab, *aa):
  pass

 def send(ab, ac, ad):
  ab.send_response(200)
  ab.send_header('Content-Type', ad)
  ab.send_header('Content-Length', str(len(ac)))
  ab.end_headers()
  ab.wfile.write(ac)

 def do_GET(ab):
  O = ab.path.split('?')[0]
  print('GET', O, flush=True) if O.startswith('/api') else None
  if O.startswith('/api/'):
   return ab.send(json.dumps(h(O, ab.server.server_port)).encode(), 'application/json')
  ae = os.path.realpath(os.path.join(u, O.lstrip('/')))
  if ae.startswith(u) and os.path.isfile(ae):
   return ab.send(open(ae, 'rb').read(), mimetypes.guess_type(ae)[0] or 'application/octet-stream')
  ab.send(v.encode(), 'text/html')

 def do_POST(ab):
  ab.rfile.read(int(ab.headers.get('Content-Length') or 0))
  ab.send(json.dumps(h(ab.path.split('?')[0], ab.server.server_port)).encode(), 'application/json')
 Q = do_POST
for C in (8798, 8799):
 threading.Thread(target=ThreadingHTTPServer(('127.0.0.1', C), l).serve_forever, daemon=True).start()
D = 'clips'
E = '(dt)=>{for(const a of document.getAnimations({subtree:true})){if(a.__t===undefined){a.__t=0}else a.__t+=dt;try{a.pause();a.currentTime=a.__t}catch(e){}}}'
F = "[...document.querySelectorAll('button')].find(b=>/^Settings/.test((b.ariaLabel||b.innerText).trim())).click()"

async def m():
 shutil.rmtree(D, ignore_errors=True)
 os.makedirs(D)
 async with async_playwright() as O:
  af = await O.chromium.launch()
  ag = {}

  async def R(am, an, ao, ap, C=8799, aq=0, ar=(1440, 810), at=False, Z='', au=None):
   av = f'http://127.0.0.1:{C}'
   aw = await af.new_context(viewport={'width': ar[0], 'height': ar[1]}, device_scale_factor=2, color_scheme='dark', has_touch=at, is_mobile=at)
   await aw.add_init_script(f"""if(!sessionStorage.getItem('i')){{localStorage.setItem('ps_theme','"dark"');localStorage.setItem('ps_glass','{aq}');sessionStorage.setItem('i','1')}}""")
   await aw.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='a[href*=github]{transition:none!important}';document.head.appendChild(s)})")
   await aw.route('**/*', lambda aF: aF.continue_() if aF.request.url.startswith(av) else aF.abort())
   ax = {'g': aq}
   aw.on('request', lambda Z: ax.update(g=1) if Z.url.endswith('/api/prefs') and 'true' in (Z.post_data or '') else None)

   async def ah(aF):
    aG = await aF.fetch()
    aH = await aG.json()
    aH['ui_glass'] = bool(ax['g'])
    await aF.fulfill(response=aG, body=json.dumps(aH))
   await aw.route('**/api/app/boot', ah)
   ay = await aw.new_page()
   await ay.clock.install()
   await ay.goto(av + an + Z)

   async def ai(aI):
    for _ in range(aI):
     await ay.clock.run_for(100)
     await ay.wait_for_timeout(25)
   await ai(28)
   await ay.evaluate('document.getAnimations().forEach(a=>{try{a.finish()}catch(e){a.__t=0}})')
   if au:
    await au(ay)
    await ai(12)
    await ay.evaluate('document.getAnimations().forEach(a=>{try{a.finish()}catch(e){}})')
   for _ in range(40):
    await ay.wait_for_timeout(8)
    await ay.evaluate(E, 1000 / 30)
    await ay.clock.run_for(33)
   az = f'{D}/{am}'
   os.makedirs(az)
   ag[am] = {}
   for ae in range(ao):
    if ae in ap:
     try:
      aF = await ap[ae](ay)
      if aF:
       ag[am][ae] = aF
     except Exception as aJ:
      print(am, ae, str(aJ)[:200])
    await ay.wait_for_timeout(15)
    await ay.evaluate(E, 1000 / 30)
    await ay.screenshot(path=f'{az}/{ae:04d}.jpg', type='jpeg', quality=92)
    await ay.clock.run_for(33)
   await aw.close()
   print(am, 'done', ag[am])

  def T(aA):

   async def ae(ay):
    aC = ay.locator(aA).first
    aE = await aC.bounding_box()
    await aC.evaluate("e=>{e.dispatchEvent(new MouseEvent('mousedown',{bubbles:true}));e.click()}")
    return [aE['x'] + aE['width'] / 2, aE['y'] + aE['height'] / 2]
   return ae

  def V(aB):

   async def ae(ay):
    await ay.fill('textarea', aB)
   return ae
  aj = 'Build a landing page for my coffee shop'
  ak = '/s/a1b2c3d4e5f6'
  await R('type', '/', 56, {4 + G: V(aj[:G + 1]) for G in range(len(aj))})
  await R('tools', ak, 46, {8: T('text=Created a file, searched')})
  await R('mcp', '/', 70, {6: T('button[aria-label=Add]'), 32: T("button:has-text('MCP')")})
  await R('skills', '/', 50, {4: T('button[aria-label=Add]'), 20: T('text=Tools & skills')})
  await R('model', '/', 40, {6: T('button[aria-label=Model]')})

  async def W(ay):
   await ay.evaluate(F)
   await ay.clock.run_for(800)
   await ay.wait_for_timeout(300)
   await ay.click('text=General')
   await ay.clock.run_for(800)
   await ay.wait_for_timeout(300)

  async def X(ay):
   aC = ay.locator('text=Ui Glass').first
   aD = aC.locator("xpath=ancestor::*[.//input or .//button or .//*[@role='switch']][1]")
   aB = aD.locator('input,[role=switch],button').first
   aE = await aB.bounding_box() or await aD.bounding_box()
   await aB.evaluate('e=>e.click()')
   for _ in range(8):
    await ay.wait_for_timeout(60)
    await ay.clock.run_for(20)
   return [aE['x'] + aE['width'] / 2, aE['y'] + aE['height'] / 2]
  await R('settings', ak, 80, {20: X}, C=8798, au=W)

  async def Y(ay):
   await ay.mouse.move(700, 300)
   await ay.mouse.wheel(0, -90)
   await ay.clock.run_for(500)
   await ay.wait_for_timeout(300)
   await ay.click('button[aria-label=Add]', force=True)
  await R('glassoff', ak, 2, {}, C=8798, au=Y)
  await R('glasson', ak, 2, {}, C=8798, aq=1, au=Y)
  al = lambda ay: ay.keyboard.press('Control+Shift+L')
  await R('theme', ak, 75, {8: al, 44: al}, C=8798, aq=1)
  await R('d_desk', ak, 2, {}, C=8798, aq=1, ar=(1600, 900))
  await R('d_lap', '/', 2, {}, aq=1, ar=(1280, 800))
  await R('d_pad', ak, 2, {}, C=8798, aq=1, ar=(1180, 820), at=True)
  await R('d_phone', ak, 2, {}, C=8798, aq=1, ar=(390, 797), at=True)
  await R('d_tv', '/', 2, {}, ar=(1280, 720), Z='?device=tv')
  json.dump(ag, open(f'{D}/marks.json', 'w'))
  await af.close()
asyncio.run(m())
