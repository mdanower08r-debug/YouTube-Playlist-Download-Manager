import sys, types, importlib.util, time, os
# Rendering-only stubs: instantiate the real Tkinter UI, but never invoke yt-dlp.
ytdlp=types.ModuleType('yt_dlp')
class DownloadCancelled(Exception): pass
ytdlp.utils=types.SimpleNamespace(DownloadCancelled=DownloadCancelled,sanitize_filename=lambda s:s)
ytdlp.YoutubeDL=object
ytdlp.version=types.SimpleNamespace(__version__='2026.12')
sys.modules['yt_dlp']=ytdlp
sys.modules['yt_dlp_ejs']=types.ModuleType('yt_dlp_ejs')
psutil=types.ModuleType('psutil')
psutil.net_io_counters=lambda: types.SimpleNamespace(bytes_recv=0,bytes_sent=0)
sys.modules['psutil']=psutil
sys.modules['mutagen']=types.ModuleType('mutagen')

spec=importlib.util.spec_from_file_location('actual_download_manager','Download_Manager.py')
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

from PIL import Image, ImageGrab, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess, shutil, math

out='tutorial_build/accurate_ui'
os.makedirs(out,exist_ok=True)

# Capture the actual main application window and Add URL dialog.
app=mod.App()
app.geometry('1020x740+0+0')
app.out_dir.set(r'C:\Users\YourName\Downloads\Playlists')
app.update(); app.update_idletasks(); time.sleep(.3); app.update()
ImageGrab.grab(bbox=(0,0,1020,740)).save(out+'/actual_main.png')

app._add_dialog()
app.update(); app.update_idletasks()
top=[w for w in app.winfo_children() if w.winfo_class()=='Toplevel'][-1]
top.geometry('+340+200')
app.update(); top.update(); app.update_idletasks()
widgets=[]
def walk(w):
    for c in w.winfo_children():
        widgets.append(c)
        walk(c)
walk(top)
for w in widgets:
    if isinstance(w,mod.tk.Text):
        w.insert('1.0','https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxxxx\nhttps://www.youtube.com/watch?v=example12345')
    if isinstance(w,mod.ttk.Entry):
        w.insert(0,'1-10')
top.update(); app.update(); time.sleep(.2)
bbox=(top.winfo_rootx(),top.winfo_rooty(),top.winfo_rootx()+top.winfo_width(),top.winfo_rooty()+top.winfo_height())
ImageGrab.grab(bbox=bbox).save(out+'/actual_add_dialog.png')
top.destroy(); app.update()

# Add sample jobs through the application's own queue-building method.
app._add_jobs([
    {'url':'https://www.youtube.com/watch?v=example12345','title':'Example video — Official Audio','folder':'','n':None},
    {'url':'https://www.youtube.com/watch?v=example67890','title':'Example playlist track','folder':'Example playlist','n':2},
])
app.update(); time.sleep(.2)
ImageGrab.grab(bbox=(0,0,1020,740)).save(out+'/actual_queue_ready.png')

# Capture the real Video selector state (MP4, Max height 1080p).
app.kind.set('Video')
app._kind_changed()
app.update(); time.sleep(.2)
ImageGrab.grab(bbox=(0,0,1020,740)).save(out+'/actual_video_options.png')

# Stage an illustrative active download using the app's actual UI state methods.
# No worker thread is started and no media is downloaded.
app.kind.set('Audio')
app._kind_changed()
app.update()
job=app.jobs[0]
now=time.time()
for j in app.jobs:
    j['run']=True
job.update(total=48234496,done=29100000,pct=60.3,speed=1850000,eta=10,fmt='MP3',t0=now-15,ts=now)
app.running=True
app.run_t0=now-15
app.cur=job
app.b_start.set_enabled(False)
app.b_stop.set_enabled(True)
app._set_status(job,'Downloading')
app.sb_msg.set('Downloading...')
app._show_detail()
app._update_overall(now)
app._tick()
app.update(); time.sleep(.2)
ImageGrab.grab(bbox=(0,0,1020,740)).save(out+'/actual_queue_downloading.png')

# Stage the final completed state and restore the real idle controls.
job.update(pct=100,done=48234496,speed=0,eta=None,dur=16)
app._set_status(job,'Complete')
app.running=False
app.run_t1=time.time()
app.b_start.set_enabled(True)
app.b_stop.set_enabled(False)
app._show_detail()
app._update_overall(time.time())
app._tick()
app.sb_msg.set('All downloads finished')
app.update(); time.sleep(.2)
ImageGrab.grab(bbox=(0,0,1020,740)).save(out+'/actual_queue_complete.png')
app.destroy()
Image.open('app_icon.ico').convert('RGBA').save(out+'/app_icon.png')
print('Captured actual Tkinter UI. Queue values are staged examples; no media was downloaded.')

W,H,FPS,DUR=1280,720,20,29.0
BASE='tutorial_build/accurate_ui'
OUT='PlaylistDownloadManager_Accurate_Realistic_Tutorial_Silent.mp4'
ICON=BASE+'/app_icon.png'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def ft(s,b=False):
    return ImageFont.truetype(BOLD if b else FONT,s)

S=0.86
APP_X=201
TITLE_Y=8
APP_Y=TITLE_Y+32
app_imgs={
    'idle':Image.open(BASE+'/actual_main.png').convert('RGB'),
    'queue':Image.open(BASE+'/actual_queue_ready.png').convert('RGB'),
    'video':Image.open(BASE+'/actual_video_options.png').convert('RGB'),
    'active':Image.open(BASE+'/actual_queue_downloading.png').convert('RGB'),
    'complete':Image.open(BASE+'/actual_queue_complete.png').convert('RGB'),
}
APP_W,APP_H=int(1020*S),int(740*S)
for k in app_imgs:
    app_imgs[k]=app_imgs[k].resize((APP_W,APP_H),Image.Resampling.LANCZOS)
dialog_content=Image.open(BASE+'/actual_add_dialog.png').convert('RGB')
D_S=.82
D_W,D_H=int(dialog_content.width*D_S),int(dialog_content.height*D_S)
dialog_content=dialog_content.resize((D_W,D_H),Image.Resampling.LANCZOS)
dd=ImageDraw.Draw(dialog_content)
dd.rectangle((8,28,D_W-8,145),fill='white')
icon=Image.open(ICON).convert('RGBA')

def rr(d,box,r,fill,outline=None,w=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)

def draw_wallpaper():
    y=np.linspace(0,1,H)[:,None,None]
    c0=np.array([12,34,64])[None,None,:]
    c1=np.array([26,71,121])[None,None,:]
    arr=np.repeat((c0*(1-y)+c1*y),W,axis=1).astype('uint8')
    im=Image.fromarray(arr,'RGB')
    lay=Image.new('RGBA',(W,H),(0,0,0,0))
    d=ImageDraw.Draw(lay)
    d.ellipse((700,-380,1520,440),fill=(25,94,155,100))
    d.ellipse((840,-230,1370,320),fill=(38,129,195,65))
    d.ellipse((-340,410,410,1150),fill=(12,58,102,75))
    im=Image.alpha_composite(im.convert('RGBA'),lay).convert('RGB')
    d=ImageDraw.Draw(im)
    for y0,label,symbol in [(82,'Recycle Bin','▤'),(190,'This PC','▣')]:
        rr(d,(37,y0,89,y0+49),10,(255,255,255,28),(207,224,245),1)
        d.text((63,y0+24),symbol,font=ft(24,True),fill=(233,244,255),anchor='mm')
        d.text((63,y0+62),label,font=ft(10),fill=(245,249,255),anchor='mm',stroke_width=1,stroke_fill=(22,39,61))
    logo=icon.resize((55,55),Image.Resampling.LANCZOS)
    im.paste(logo,(36,292),logo)
    d=ImageDraw.Draw(im)
    d.text((64,353),'Playlist Download Manager',font=ft(9),fill=(255,255,255),anchor='mm',stroke_width=1,stroke_fill=(22,39,61))
    d.rectangle((0,682,W,H),fill=(236,241,247,245))
    d.line((0,682,W,682),fill=(194,205,220),width=1)
    icons=[('⊞',(24,95,175)),('⌕',(86,101,117)),('▣',(90,110,133)),('◉',(42,129,202)),('▰',(88,107,133)),('📁',(220,168,40))]
    xs=[490,535,580,625,670,715]
    for (glyph,col),x in zip(icons,xs):
        rr(d,(x,690,x+34,714),6,(255,255,255,160))
        d.text((x+17,702),glyph,font=ft(18,True),fill=col,anchor='mm')
    d.text((1072,696),'ENG',font=ft(9,True),fill=(68,82,101),anchor='mm')
    d.text((1160,694),'2:35 PM',font=ft(9),fill=(57,69,85),anchor='mm')
    d.text((1160,706),'12/05/2026',font=ft(8),fill=(93,105,120),anchor='mm')
    return im

WALL=draw_wallpaper()

def draw_app_window(base,key):
    im=base.copy()
    d=ImageDraw.Draw(im)
    shadow=Image.new('RGBA',(W,H),(0,0,0,0))
    sd=ImageDraw.Draw(shadow)
    rr(sd,(APP_X+5,TITLE_Y+8,APP_X+APP_W+5,APP_Y+APP_H+8),10,(0,0,0,100))
    shadow=shadow.filter(ImageFilter.GaussianBlur(12))
    im=Image.alpha_composite(im.convert('RGBA'),shadow).convert('RGB')
    d=ImageDraw.Draw(im)
    rr(d,(APP_X-2,TITLE_Y-2,APP_X+APP_W+2,APP_Y+APP_H+2),9,(244,247,251),(88,105,129),1)
    d.rectangle((APP_X,TITLE_Y,APP_X+APP_W,TITLE_Y+32),fill=(248,250,253))
    mini=icon.resize((23,23),Image.Resampling.LANCZOS)
    im.paste(mini,(APP_X+9,TITLE_Y+4),mini)
    d=ImageDraw.Draw(im)
    d.text((APP_X+39,TITLE_Y+16),'Playlist Download Manager',font=ft(12),fill=(37,49,66),anchor='lm')
    d.text((APP_X+APP_W-76,TITLE_Y+16),'—',font=ft(13),fill=(65,77,93),anchor='mm')
    d.rectangle((APP_X+APP_W-54,TITLE_Y+9,APP_X+APP_W-40,TITLE_Y+23),outline=(84,96,112),width=1)
    d.text((APP_X+APP_W-18,TITLE_Y+16),'×',font=ft(18),fill=(65,77,93),anchor='mm')
    im.paste(app_imgs[key],(APP_X,APP_Y))
    return im

BG_IDLE=draw_app_window(WALL,'idle')
BG_QUEUE=draw_app_window(WALL,'queue')
BG_VIDEO=draw_app_window(WALL,'video')
BG_ACTIVE=draw_app_window(WALL,'active')
BG_COMPLETE=draw_app_window(WALL,'complete')

def dialog_layer(im,t):
    x,y=370,180
    shadow=Image.new('RGBA',(W,H),(0,0,0,0))
    sd=ImageDraw.Draw(shadow)
    rr(sd,(x+4,y+7,x+D_W+4,y+D_H+35),10,(0,0,0,130))
    im=Image.alpha_composite(im.convert('RGBA'),shadow.filter(ImageFilter.GaussianBlur(8))).convert('RGB')
    d=ImageDraw.Draw(im)
    rr(d,(x,y,x+D_W,y+D_H+31),7,(248,250,253),(104,119,139),1)
    d.rectangle((x+1,y+1,x+D_W-1,y+30),fill=(247,249,252))
    d.text((x+13,y+15),'Add URL',font=ft(12),fill=(39,51,68),anchor='lm')
    d.text((x+D_W-16,y+15),'×',font=ft(18),fill=(68,81,99),anchor='mm')
    content=dialog_content.copy()
    dc=ImageDraw.Draw(content)
    lines=['https://www.youtube.com/playlist?list=PLxxxxxxxxxxxxxxxx',
           'https://www.youtube.com/watch?v=example12345']
    full='\n'.join(lines)
    q=max(0,min(1,(t-5.8)/1.6))
    n=int(len(full)*q)
    typed=full[:n]
    yy=31
    for line in typed.split('\n'):
        dc.text((13,yy),line,font=ImageFont.truetype(MONO,10),fill=(20,25,34))
        yy+=15
    if q<1:
        last=typed.split('\n')[-1]
        tw=dc.textbbox((0,0),last,font=ImageFont.truetype(MONO,10))[2]
        cy=31+(len(typed.split('\n'))-1)*15
        dc.line((13+tw+1,cy-1,13+tw+1,cy+11),fill=(30,92,170),width=1)
    im.paste(content,(x+7,y+32))
    return im

def caption_panel(im,step,head,desc,detail=None):
    d=ImageDraw.Draw(im,'RGBA')
    box=(1085,270,1265,486)
    rr(d,box,14,(7,24,47,222),(143,183,222,100),1)
    cx=1175
    d.ellipse((cx-19,284,cx+19,322),fill=(15,123,215,255))
    d.text((cx,303),str(step),font=ft(19,True),fill=(255,255,255),anchor='mm')
    d.text((cx,338),f'STEP {step} / 6',font=ft(11,True),fill=(125,207,255),anchor='mm')
    y=360
    for line in [head]+(desc.split('|') if desc else []):
        ishead=(line==head)
        f=ft(11 if ishead else 9,ishead)
        color=(255,255,255) if ishead else (210,225,243)
        words=line.split()
        cur=''
        for word in words:
            cand=(cur+' '+word).strip()
            if d.textbbox((0,0),cand,font=f)[2] <= 150:
                cur=cand
            else:
                d.text((1100,y),cur,font=f,fill=color)
                y+=15
                cur=word
        if cur:
            d.text((1100,y),cur,font=f,fill=color)
            y+=15
        if ishead: y+=6
    if detail:
        d.text((1100,466),detail,font=ft(7),fill=(158,194,225))
    return im

def mapxy(x,y):
    return APP_X+int(x*S),APP_Y+int(y*S)

keyframes=[
    (0.0,65,325),(0.7,65,325),(1.2,65,325),(1.5,65,325),(2.2,65,325),
    (2.6,*mapxy(38,74)),(3.4,*mapxy(38,74)),(4.25,*mapxy(38,74)),(4.55,*mapxy(38,74)),
    (5.0,430,275),(5.8,430,275),(6.3,480,270),(7.2,560,280),(8.1,725,386),(8.45,725,386),
    (9.0,*mapxy(150,160)),(10.3,*mapxy(495,160)),(11.0,*mapxy(675,160)),
    (12.0,*mapxy(950,126)),(13.0,*mapxy(950,126)),
    (14.0,*mapxy(139,190)),(15.0,*mapxy(139,190)),
    (16.5,*mapxy(139,190)),(17.4,*mapxy(139,190)),
    (18.4,*mapxy(99,70)),(18.8,*mapxy(99,70)),
    (19.0,*mapxy(470,585)),(20.2,*mapxy(470,585)),
    (22.0,*mapxy(335,72)),(23.0,*mapxy(335,72)),(25.0,*mapxy(335,72)),
    (27.0,1100,620),(28.9,1100,620)
]
clicks=[1.5,4.25,8.45,10.3,11.0,12.0,15.0,17.4,18.8,20.2,23.0]

def cursor_pos(t):
    for i in range(len(keyframes)-1):
        a=keyframes[i]; b=keyframes[i+1]
        if a[0] <= t <= b[0]:
            u=(t-a[0])/(b[0]-a[0]) if b[0]>a[0] else 1
            u=u*u*(3-2*u)
            return int(a[1]+(b[1]-a[1])*u),int(a[2]+(b[2]-a[2])*u)
    return keyframes[-1][1:]

def draw_cursor(im,x,y,t):
    d=ImageDraw.Draw(im,'RGBA')
    for ct in clicks:
        dt=t-ct
        if 0<=dt<.36:
            r=7+dt*46
            alpha=int(160*(1-dt/.36))
            d.ellipse((x-r,y-r,x+r,y+r),outline=(28,142,255,alpha),width=3)
    pts=[(x,y),(x+1,y+24),(x+7,y+18),(x+14,y+31),(x+20,y+28),(x+13,y+16),(x+22,y+16)]
    d.polygon(pts,fill=(255,255,255,255),outline=(16,22,31,255))
    d.line(pts+[pts[0]],fill=(20,24,31,255),width=2)

def frame_at(t):
    if t<2.5:
        im=WALL.copy()
        d=ImageDraw.Draw(im,'RGBA')
        if 1.1<t<2.1:
            d.rounded_rectangle((24,286,104,368),radius=8,outline=(112,191,255,170),width=2)
        im=caption_panel(im,1,'Open the app','Double-click the|Playlist Download Manager|desktop shortcut.')
    elif t<5.0:
        im=BG_IDLE.copy()
        im=caption_panel(im,1,'Open the app','The main window shows|download controls and|your queue.')
    elif t<8.8:
        im=BG_IDLE.copy()
        im=dialog_layer(im,t)
        im=caption_panel(im,2,'Add video or playlist URLs','One URL per line.|Optional: set playlist|items like 1-10.')
    elif t<11.6:
        im=BG_QUEUE.copy()
        im=caption_panel(im,3,'Choose format and quality','Audio or Video.|Select a format and|bitrate / max height.')
    elif t<13.8:
        im=BG_VIDEO.copy()
        im=caption_panel(im,3,'Video options','MP4, MKV or WEBM.|Choose Best or a max|height such as 1080p.')
    elif t<19.0:
        im=BG_IDLE.copy()
        if t<16.2:
            im=caption_panel(im,4,'Choose where to save','Use Save to or Browse|to choose an output folder.')
        else:
            im=caption_panel(im,5,'Enable music cover art','Optional for MP3, M4A,|FLAC and OPUS.|1280 × 720 (16:9).')
    elif t<23.0:
        im=BG_ACTIVE.copy()
        im=caption_panel(im,6,'Start the queue','Track status, progress,|speed and time left.')
    elif t<27.0:
        im=BG_COMPLETE.copy()
        im=caption_panel(im,6,'Find your downloaded files','Click Open folder after|the queue has finished.',detail='Example queue status — demo only')
    else:
        im=WALL.copy()
        d=ImageDraw.Draw(im)
        rr(d,(245,185,1035,520),25,(10,34,68),(102,163,215),2)
        logo=icon.resize((108,108),Image.Resampling.LANCZOS)
        im.paste(logo,(320,280),logo)
        d=ImageDraw.Draw(im)
        d.text((462,300),'Playlist Download Manager',font=ft(31,True),fill=(255,255,255))
        d.text((462,355),'Quick-start complete',font=ft(21),fill=(169,216,255))
        d.text((462,410),'Sample interface demonstration • No real download performed',font=ft(13),fill=(209,226,245))
    x,y=cursor_pos(t)
    draw_cursor(im,x,y,t)
    return im

cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','ultrafast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',OUT]
p=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
try:
    for i in range(int(DUR*FPS)):
        t=i/FPS
        im=frame_at(t)
        p.stdin.write(np.asarray(im,dtype=np.uint8).tobytes())
    p.stdin.close()
    err=p.stderr.read().decode('utf-8','ignore')
    rc=p.wait()
    if rc: raise RuntimeError(err[-4000:])
except Exception:
    p.kill()
    raise
probe=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration,size:stream=codec_name,width,height,r_frame_rate','-of','json',OUT],capture_output=True,text=True,check=True)
print(probe.stdout)
print('Created',OUT,os.path.getsize(OUT),'bytes')
print('Uses actual Tkinter UI screenshots captured from Download_Manager.py; 0 audio streams.')
