"""Covers for the three grouped audiobook Shorts, with the supplied portrait."""
from pathlib import Path
import sys
from PIL import Image
import numpy as np
from video_automation.longform.thumb import stack_headline

ROWS = {
 'six-steps': ['6 Steps.', '[No Copies.]'],
 'topic-book': ['Your Idea.', '[Your Book.]'],
 'facts-voice': ['7 Of 13', '[Were Wrong.]'],
 'cover-stores': ['Cover Text', '[Must Match.]'],
}
def main():
 out=Path.home()/'Desktop'
 face=Image.open(Path.home()/'Movies/OktAI/faces/thoughtful.png').convert('RGBA')
 face.thumbnail((980,980),Image.Resampling.LANCZOS)
 for tag,rows in ROWS.items():
  if sys.argv[1:] and tag not in sys.argv[1:]:continue
  y=np.linspace(9,29,1920,dtype=np.uint8)
  rgb=np.repeat(y[:,None,None],1080,axis=1);rgb=np.repeat(rgb,3,axis=2)
  canvas=Image.fromarray(rgb,'RGB').convert('RGBA')
  canvas.alpha_composite(face,((1080-face.width)//2,1680-face.height))
  stack_headline(canvas, rows, (65,280,950,410), max_size=155,
                 accent='red' if tag=='facts-voice' else 'yellow')
  target=out/f'ai-audiobooks-short-{tag}-cover.jpg'
  canvas.convert('RGB').save(target,quality=94)
  print(target)
if __name__=='__main__':main()
