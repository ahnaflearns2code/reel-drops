import sys,base64,subprocess,time,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
mode=sys.argv[1]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/b19'));threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.set_default_timeout(120000)
    g.on('console',lambda m:'GPU stall' in m.text or '404' in m.text or print('C',m.text[:300]));g.on('pageerror',lambda e:print('ERR',e))
    g.goto(f'http://127.0.0.1:{sv.server_port}/index.html');g.wait_for_function('window.ready',timeout=30000)
    f=lambda t:base64.b64decode(g.evaluate(f'shot({t})').split(',')[1])
    if mode=='s':
        os.makedirs('st',exist_ok=True)
        for t in sys.argv[2:]:
            a=time.time();open(f'st/{float(t):05.2f}.jpg','wb').write(f(t));print(t,round(time.time()-a,2),flush=True)
    else:
        i0,i1,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','mjpeg','-framerate','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(i0,i1):
            P.stdin.write(f(i/30))
            if i%50==0:print(i,flush=True)
        P.stdin.close();assert P.wait()==0;os.rename(o+'.tmp.mp4',o)
    b.close()
