"""CYD Browser v3.2. Separate cookies per board."""
import argparse, asyncio, contextlib, ipaddress, socket, struct, time
from urllib.parse import quote_plus, urlsplit
from playwright.async_api import async_playwright, Error

PORT=8890
BEACON=8082
WIDTH,HEIGHT=320,198
MAX_JPEG=60000
from pathlib import Path
import os,json
import win32crypt
DATA=Path(os.environ['LOCALAPPDATA'])/'CYD Browser'
ENGINES={'Яндекс':'https://yandex.ru/search/?text=','Google':'https://www.google.com/search?q=','DuckDuckGo':'https://duckduckgo.com/?q='}
HOME="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<style>*{box-sizing:border-box}body{margin:0;padding:13px 12px;background:#0c1624;color:#eef6ff;font:14px 'Segoe UI',sans-serif;user-select:none}
header{margin-bottom:11px;font-size:18px;font-weight:600}b{color:#61dbc6;font-size:12px;float:right;margin-top:6px}
button{border:none;text-align:left;background:#203449;color:#eef6ff;border-radius:10px;height:44px;width:100%;padding:0 12px;font:15px 'Segoe UI'}strong{float:right;color:#61dbc6}
nav{display:flex;gap:6px;margin-top:6px}span{flex:1;background:#17283c;color:#f1f8ff;text-align:center;padding:11px 0;border-radius:9px;font-size:14px}span:last-child{flex:1.35}
.active{color:#082324;background:#61dbc6;font-weight:600}
footer{margin-top:9px;color:#99aec7;font-size:13px}</style>
<header><b>НА СВЯЗИ</b>CYD Browser</header>
<button><strong>GO</strong>Поиск или адрес сайта</button>
<footer>Искать через</footer><nav><span>Яндекс</span><span>Google</span><span>DuckDuckGo</span></nav>
<footer>Лупа — поиск · BOOT — меню</footer>"""
HOME_URL="data:text/html;charset=utf-8,"+quote_plus(HOME).replace('+','%20')
def load_state(path):
    if path and path.exists():
        try:return json.loads(win32crypt.CryptUnprotectData(path.read_bytes(),None,None,None,1)[1])
        except Exception:print('Не удалось прочитать профиль CYD')
    return {}
async def save_state(path,ctx,engine):
    if not path:return
    path.parent.mkdir(parents=True,exist_ok=True)
    data=json.dumps(dict(engine=engine,cookies=await ctx.cookies())).encode()
    tmp=path.with_suffix('.tmp')
    tmp.write_bytes(win32crypt.CryptProtectData(data,'CYD',None,None,None,1))
    tmp.replace(path)
def address(query,engine='Google'):
    q=query.strip()
    if not q:return HOME_URL
    if ' ' not in q and '.' in q and '://' not in q:q='https://'+q
    if q.lower().startswith(('http://','https://')) and urlsplit(q).hostname:return q
    return ENGINES[engine]+quote_plus(q)

async def launch(playwright,desktop=False):
    for channel in ('chrome','msedge',None):
        try:
            return await playwright.chromium.launch(channel=channel,headless=not desktop,chromium_sandbox=True,args=["--window-position=-8000,-8000","--disable-backgrounding-occluded-windows","--disable-renderer-backgrounding"] if desktop else [])
        except Error:
            if channel is None:raise

class Session:
    def __init__(self,reader,writer,context,path=None):
        self.path=path
        self.pc=False
        self.engine="Google"
        self.cdp=None
        self.r,self.w,self.ctx=reader,writer,context
        self.credit=asyncio.Event()
        self.changed=asyncio.Event()
        self.zoom=100
        self.quality=68
        self.fast=0
        self.nav=None
        self.search=False
        self.force=True
    async def open(self):
        state=load_state(self.path)
        if state.get('engine') in ENGINES:self.engine=state['engine']
        if state.get('cookies'):
            with contextlib.suppress(Error):await self.ctx.add_cookies(state['cookies'])
        self.page=await self.ctx.new_page()
        self.page.set_default_timeout(3000)
        await self.page.goto(HOME_URL)
        await self.highlight()
        if self.path:
            self.cdp=await self.ctx.new_cdp_session(self.page)
            self.win=(await self.cdp.send('Browser.getWindowForTarget'))['windowId']
            await self.window(False)
        self.page.on('popup' ,lambda popup:asyncio.create_task(self.popup(popup)))
        self.page.on('dialog',lambda dialog:asyncio.create_task(dialog.dismiss()))
    async def highlight(self):
        await self.page.evaluate("(name)=>document.querySelectorAll('nav span').forEach(el=>el.classList.toggle('active',el.textContent===name))",self.engine)
    async def window(self,on):
        if not self.cdp:return
        await self.cdp.send('Browser.setWindowBounds',dict(windowId=self.win,bounds={'windowState':'normal'}))
        await self.cdp.send('Browser.setWindowBounds',dict(windowId=self.win,bounds=dict(left=45 if on else -8000,top=45 if on else -8000,width=970,height=760)))
        await self.page.set_viewport_size(dict(width=920,height=600) if on else dict(width=WIDTH,height=HEIGHT))
        self.pc=on
        if on:await self.page.bring_to_front()
        self.force=True
        self.changed.set()
    async def watch(self):
        marker=self.path.with_suffix('.toggle')
        marker.unlink(missing_ok=True)
        while True:
            for i in range(25):
                await asyncio.sleep(.2)
                if marker.exists():
                    marker.unlink(missing_ok=True)
                    with contextlib.suppress(Error):await self.window(not self.pc)
            with contextlib.suppress(OSError,Error):await save_state(self.path,self.ctx,self.engine)
    async def popup(self,popup):
        try:
            await popup.wait_for_load_state('domcontentloaded',timeout=4000)
        except Error:pass
        try:
            url=popup.url
            await popup.close()
            if url.startswith(('http://','https://')):self.navigate('go',url)
        except Error:pass
    def navigate(self,what,url=None):
        if self.nav and not self.nav.done():self.nav.cancel()
        async def run():
            try:
                opts=dict(wait_until='commit',timeout=15000)
                if what=='go':await self.page.goto(url,**opts)
                elif what=='back':await self.page.go_back(**opts)
                elif what=='forward':await self.page.go_forward(**opts)
                elif what=='reload':await self.page.reload(**opts)
                if self.page.url==HOME_URL:
                    await self.page.wait_for_load_state('domcontentloaded')
                    await self.highlight()
                elif self.zoom!=100:await self.scale()
            except Error:pass
            self.changed.set()
        self.nav=asyncio.create_task(run())
    async def scale(self):
        await self.page.evaluate('(z)=>{document.documentElement.style.zoom=z+"%"}',self.zoom)
    async def commands(self):
        p=self.page
        while True:
            line=await asyncio.wait_for(self.r.readline(),90)
            if not line:return
            cmd,_,val=line.rstrip(b'\r\n').decode('utf8').partition(' ')
            if cmd=='next':
                self.credit.set()
                continue
            try:
                if cmd=='desktop':
                    await self.window(not self.pc)
                    continue
                if self.pc:
                    if cmd=='tap':await self.window(False)
                    continue
                if cmd=='tap':
                    x,y=map(int,val.split())
                    if 0<=x<WIDTH and 0<=y<HEIGHT:
                        if p.url==HOME_URL:
                            item=await p.evaluate('([x,y])=>{let e=document.elementFromPoint(x,y);return e?.closest("button")?"search":e?.closest("span")?.textContent}',[x,y])
                            if item=="search":self.search=True
                            elif item in ENGINES:
                                self.engine=item
                                await self.highlight()
                                await save_state(self.path,self.ctx,self.engine)
                        else:await p.mouse.click(x,y)
                elif cmd in ('scroll','hscroll'):
                    x,y,dy=map(int,val.split())
                    await p.mouse.move(max(0,min(319,x)),max(0,min(197,y)))
                    delta=max(-800,min(800,dy))
                    if cmd=='hscroll':await p.mouse.wheel(delta,0)
                    else:await p.mouse.wheel(0,delta)
                elif cmd in ('back','forward','reload'):self.navigate(cmd)
                elif cmd=='home':self.navigate('go',HOME_URL)
                elif cmd=='go':self.navigate('go',address(val,self.engine))
                elif cmd=='text':await p.keyboard.insert_text(val)
                elif cmd=='key' and val in ('Enter','Backspace','Tab','Escape'):await p.keyboard.press(val)
                elif cmd=='zoom' and p.url!=HOME_URL:
                    self.zoom=max(60,min(180,int(val)))
                    await self.scale()
                elif cmd=='quality':self.quality=max(35,min(85,int(val)))
                elif cmd=='refresh':self.force=True
                elif cmd=='ping':continue
            except (Error,ValueError):pass
            self.fast=time.monotonic()+.65
            self.changed.set()
    async def frames(self):
        prev=b''
        last=time.monotonic()
        self.force=True
        while True:
            await self.credit.wait()
            self.changed.clear()
            now=time.monotonic()
            if self.pc:
                self.w.write(b'JPG3'+struct.pack('>I',len(PC_IMAGE))+PC_IMAGE)
                await asyncio.sleep(.15)
            elif self.search:
                self.search=False
                self.w.write(b'SRCH'+bytes(4))
            else:
                try:
                    shot=await self.page.screenshot(type='jpeg',quality=self.quality,timeout=2000)
                    if len(shot)>MAX_JPEG:shot=await self.page.screenshot(type='jpeg',quality=34,timeout=2000)
                except Error:
                    if self.page.is_closed():return
                    await asyncio.sleep(.1)
                    continue
                if self.pc:continue
                if len(shot)>MAX_JPEG:raise ValueError('oversize JPEG')
                if shot==prev and not self.force:
                    if now-last<1:
                        try:await asyncio.wait_for(self.changed.wait(),.025 if now<self.fast else .125)
                        except asyncio.TimeoutError:pass
                        continue
                    self.w.write(b'IDLE'+bytes(4))
                else:
                    self.w.write(b'JPG3'+struct.pack('>I',len(shot))+shot)
                    prev=shot
                    self.force=False
            self.credit.clear()
            await self.w.drain()
            last=time.monotonic()
    async def run(self):
        await self.open()
        jobs=[asyncio.create_task(self.commands()),asyncio.create_task(self.frames())]
        if self.path:jobs.append(asyncio.create_task(self.watch()))
        try:
            done,_=await asyncio.wait(jobs,return_when=asyncio.FIRST_COMPLETED)
            for task in done:task.result()
        finally:
            if self.nav:self.nav.cancel()
            for task in jobs:task.cancel()
            await asyncio.gather(*jobs,return_exceptions=True)

async def beacon(port,board):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET,socket.SO_BROADCAST,1)
        while True:
            with contextlib.suppress(OSError):sock.sendto(f'CYD3:{port}'.encode(),(board,BEACON))
            await asyncio.sleep(.65)

async def serve(browser,board,port,host='0.0.0.0',path=None):
    lock=asyncio.Lock()
    async def connect(r,w):
        ip=w.get_extra_info('peername')[0]
        try:
            if ip!=board or lock.locked():return
            async with lock:
                if await asyncio.wait_for(r.readline(),4)!=b'CYD3\n':return
                print('Подключена плата',ip,flush=True)
                ctx=await browser.new_context(viewport={'width':WIDTH,'height':HEIGHT},device_scale_factor=1,is_mobile=True,has_touch=True,accept_downloads=False,permissions=[])
                session=Session(r,w,ctx,path)
                try:await session.run()
                finally:
                    try:
                        if session.cdp and session.pc:await session.window(False)
                        await save_state(path,ctx,session.engine)
                    finally:await ctx.close()
        except (OSError,ValueError,asyncio.TimeoutError,Error) as e:print('Сеанс завершён',type(e).__name__)
        finally:
            w.close()
            with contextlib.suppress(OSError):await w.wait_closed()
    return await asyncio.start_server(connect,host,port,limit=1024)
PC_IMAGE=(Path(__file__).parent/'pc.jpg').read_bytes()
async def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--board')
    parser.add_argument('--toggle',action='store_true')
    parser.add_argument('--port',type=int,default=PORT)
    args=parser.parse_args()
    DATA.mkdir(parents=True,exist_ok=True)
    if args.toggle:
        (DATA/'active').read_text().strip()
        (DATA/(str(ipaddress.IPv4Address((DATA/'active').read_text().strip()))+'.toggle')).touch()
        return
    board=str(ipaddress.IPv4Address(args.board or input('IP платы с экрана CYD > ').strip()))
    async with async_playwright() as pw:
        browser=await launch(pw,True)
        try:
            server=await serve(browser,board,args.port,path=DATA/(board+'.dat'))
            (DATA/'active').write_text(board)
            print(f'CYD Browser 3.2 · порт {args.port} · ожидаю {board}',flush=True)
            async with server:await asyncio.gather(server.serve_forever(),beacon(args.port,board))
        finally:await browser.close()

if __name__=='__main__':
    try:asyncio.run(main())
    except KeyboardInterrupt:pass

