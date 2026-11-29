"""One combined vertical audiobook Short, following the editor's 2026-11-29 cut list.
Original recorded lines and long-form pictures; all six steps, in order.
Facts tightened and existing CAM takes added at the editor's request.
The unsteady 'That became' sentence is deliberately not used.
"""
import importlib.util
from pathlib import Path
from video_automation.crypto.shots import Shot
from video_automation.oktai import build_short, from_long, screen
_spec=importlib.util.spec_from_file_location('audiobook_long',Path(__file__).resolve().parents[1]/'oktai-long/ai-audiobooks.py')
LONG=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(LONG)
NAME=LONG.NAME
TITLE='How I Made 5 AI Audiobooks Without Copying: All 6 Steps'
SOURCE_POST=None
DEMAND='The approved audiobook long form, condensed in the exact sequence requested on 2026-11-29.'
COVER_STYLE='text'
INTRO=('I made five audiobooks with AI,','and none of them is a copy.')
KEYS=[
 'INTRO', "I wanted to find out if there's an honest way", 'So I made five audiobooks with AI',
 'Here are the six steps I follow',
 "Let's start with the first step", 'Most of my books started',
 'The second step', "I don't copy other books", 'My model was a short audiobook on Spotify',
 'The third step', 'This one surprised me', 'On my first book', 'Seven were wrong',
 'So now every fact goes into',
 'The fourth step', 'All five books are read by Kokoro', "It's a mix of two of its male voices",
 'The fifth step', 'Claude writes a prompt', 'Every cover follows the same layout',
 'black', 'a huge white title', 'and one picture behind it', 'That way',
 'And the last step', 'I use three',
 'The AI wrote the drafts', 'But the topic', "That's what makes a book worth listening to",
 'So pick something you already know',
]
extra={'INTRO':(INTRO,Shot(graphic='logos',payload=(LONG.SHELF[0],'AI AUDIOBOOKS - WITHOUT COPYING'),together=True),0.35)}
SENTENCES,SHOTS,GAPS=from_long(LONG.SECTIONS,KEYS,extra)
for i,key in enumerate(KEYS):
 if key in ["Let's start with the first step",'The second step','The third step','The fourth step','The fifth step','And the last step']:
  GAPS[i]=0.4 # Keep the spoken timeline introductions, without the long-form hold.
 if key=='On my first book':
  SHOTS[i]=LONG.book('tinnitus',verdict=('wrong','7 of 13 overstated'),verdict_at=0.45)
 if key=='Seven were wrong':
  SHOTS[i]=None # Hold the earlier cover and its already-visible verdict.
 if key=='Most of my books started':
  SHOTS[i]=screen(NAME,'claude-book-six-steps-v',LONG.CLAUDE_BOOK,vertical=True,zoom=1.0,idle=1.0)
 if key=='Claude writes a prompt':
  SHOTS[i]=screen(NAME,'claude-cover-six-steps-v',LONG.CLAUDE_COVER,vertical=True,zoom=1.0,idle=1.0,at=2.5)
# Existing long-form CAM lines, placed below the graphics in free space.
FACE=[("I wanted to find out if there's an honest way",4.5),
      ('So pick something you already know',4.5)]
PICKUPS=[]
PINS={**LONG.PINS,' '.join(INTRO):(1053.80,1058.10),
      'Seven were wrong,':(585.55,587.53)}
# Preserve the nasal ending of 'wrong'; stop in the silence before 'or'.
DROPS=[d for d in LONG.DROPS if tuple(d)!=(587.33,587.56)]

def repair_closing_captions(path):
 # Full-recording ASR stretched this list's word times. This is a graphic
 # without burned captions; keep the three clauses readable in its SRT.
 blocks=path.read_text().strip().split('\n\n')
 wanted=['But the topic,','the checking,','the judging were mine.']
 for i in range(len(blocks)-2):
  rows=[b.splitlines() for b in blocks[i:i+3]]
  if [' '.join(r[2:]) for r in rows]!=wanted:
   continue
  start=rows[0][1].split(' --> ')[0]
  end=rows[2][1].split(' --> ')[1]
  blocks[i:i+3]=['1\n'+start+' --> '+end+'\nBut the topic, the checking,\nthe judging were mine.']
  break
 for i,b in enumerate(blocks,1):
  lines=b.splitlines();lines[0]=str(i);blocks[i-1]='\n'.join(lines)
 path.write_text('\n\n'.join(blocks)+'\n')

def caption_texts():
 # Graphic cards already carry their own readable text. Keep bottom captions
 # on footage/screens and the two facecam asides, where they have clear space.
 allowed=set();active=None
 for key,sent,shot in zip(KEYS,SENTENCES,SHOTS):
  if shot is not None:active=shot
  face_line=any(key.startswith(item[0]) or item[0].startswith(key) for item in FACE)
  if (active is not None and not active.graphic) or face_line:
   for chunk in sent:
    text=chunk if isinstance(chunk,str) else chunk[0]
    allowed.add(' '.join(text.split()))
 return allowed

def burn_bottom_captions(video,source=None):
 # One consistent subtitle band below the existing facecam (ends at y=1700).
 # Work from the repaired SRT so the closing list never flashes for 50 ms.
 import cv2
 import numpy as np
 import os
 import subprocess
 import tempfile
 from PIL import Image
 from video_automation.core.facecam import read_srt
 from video_automation.core.vertical import render_text_png,FONT_CAPTION,FONT_CAPTION_INDEX
 all_cues=read_srt(video.with_suffix('.srt'))
 allowed=caption_texts()
 cues=[c for c in all_cues if ' '.join(c[2].split()) in allowed]
 # Retain the clean picture for later caption-only revisions.
 if source is None:
  source=video.parent/f'.{video.stem}-work'/'caption-free.mp4'
  source.parent.mkdir(parents=True,exist_ok=True)
  subprocess.run(['cp','-c',str(video),str(source)],check=True)
 font=FONT_CAPTION
 layers=[]
 with tempfile.TemporaryDirectory(prefix='audiobook-bottom-captions-') as tmp:
  for i,(a,b,text) in enumerate(cues):
   png=Path(tmp)/f'cap{i:03d}.png'
   render_text_png(text,png,size=42,font_path=str(font),font_index=FONT_CAPTION_INDEX,y_frac=0.925,
                   stroke=3,max_w=880)
   im=Image.open(png).convert('RGBA');box=im.getbbox()
   assert box and box[1]>1720 and box[3]<1880,(text,box)
   pixels=np.array(im.crop(box))
   alpha=pixels[:,:,3:4].astype(np.float32)/255
   layers.append((a,b,box,pixels[:,:,:3][:,:,::-1].astype(np.float32),alpha))
 cap=cv2.VideoCapture(str(source));fps=cap.get(cv2.CAP_PROP_FPS)
 out=video.with_name(video.stem+'.captioned.mp4')
 cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24',
      '-s','1080x1920','-r',str(fps),'-i','pipe:0','-i',str(source),
      '-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','medium',
      '-crf','17','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(out)]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 frame=0;ci=0
 try:
  while True:
   ok,img=cap.read()
   if not ok:break
   t=frame/fps
   while ci<len(layers) and t>=layers[ci][1]:ci+=1
   if ci<len(layers) and layers[ci][0]<=t<layers[ci][1]:
    _,_,(x,y,r,b),rgb,alpha=layers[ci]
    roi=img[y:b,x:r]
    img[y:b,x:r]=(rgb*alpha+roi.astype(np.float32)*(1-alpha)).astype(np.uint8)
   proc.stdin.write(img.tobytes());frame+=1
 finally:
  cap.release();proc.stdin.close()
 if proc.wait()!=0:raise RuntimeError('Bottom-caption export failed')
 os.replace(out,video)
 print(f'bottom captions: {len(cues)} of {len(all_cues)} cues, {frame} frames',flush=True)

def main():
 out,duration=build_short(SENTENCES,SHOTS,NAME,face=FACE,hook=None,last=None,
  gap=GAPS,opener_holds=True,emblem='microphone',window=None,pins=PINS,
  drops=DROPS,tag='six-steps',free=True,burn_captions=False)
 repair_closing_captions(out.with_suffix('.srt'))
 burn_bottom_captions(out)
 out.with_suffix('.txt').write_text(TITLE+'\n\n'+'\n'.join(' '.join(s) for s in SENTENCES)+'\n\nFull video: https://www.youtube.com/watch?v=pqJk3qrD45Y\nFree audiobook planner: https://oktayshakirov.com/prompts/ai-audiobook-planner/\n')
 print('RENDERED',out,round(duration,3),flush=True)
if __name__=='__main__':main()
