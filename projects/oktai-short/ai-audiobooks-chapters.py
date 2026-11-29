"""Three companion Shorts from the approved audiobook recording.
Two chapters per Short; no new narration and no changes to the published pair.
Run with [topic-book|facts-voice|cover-stores|all].
"""
import os
import importlib.util
import sys
from pathlib import Path
from video_automation.crypto.shots import Shot
from video_automation.oktai import build_short, from_long
_spec = importlib.util.spec_from_file_location('audiobooks_long', Path(__file__).resolve().parents[1] / 'oktai-long/ai-audiobooks.py')
LONG = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(LONG)
NAME = LONG.NAME
SOURCE_POST = None
DEMAND = 'Companion edits from the approved AI audiobook long form; no new demand research.'
COVER_STYLE = 'text'
# 2026-11-28 review: establish the AI audiobook project and the no-copying
# premise before any chapter detail. This is his clean, existing Short read.
INTRO = ('I made five audiobooks with AI,', 'and none of them is a copy.')
INTRO_PIN = {' '.join(INTRO): (1053.80, 1058.10)}
PLANS = {
 'topic-book': ('AI Audiobooks: Copy the Format, Not the Book', [
  "I don't copy other books", 'Most of my books started',
  'Every time a video went wrong', 'So I asked Claude', 'That became Stop Making',
  'Then it writes three or four', 'A wrong tone in chapter three',
  'If you make an audiobook, copy the format']),
 'facts-voice': ('AI Audiobooks: Check the Facts Before the Voice', [
  'On my first book', 'Seven were wrong', 'or bigger than the truth',
  'The draft said roughly half', 'The real studies said',
  'So now every fact goes into', 'All five books are read by Kokoro',
  'A store reviewer flagged', 'So now Claude checks how',
  'If you make an audiobook, check every number']),
 'cover-stores': ('My AI Audiobook Was Rejected: Check These First', [
  'My first book was rejected', 'But image models misspell words',
  'I use three', 'Every store has its own rules',
  'And each store asks for different files', 'A track with no silence',
  'So now Claude makes every file', 'If you publish an audiobook']),
}

def lines(tag):
 title, keys = PLANS[tag]
 sentences, shots, gaps = from_long(LONG.SECTIONS, keys)
 if tag == 'topic-book':
  shots[0] = Shot(graphic='tiles', payload=([('~1 h', 'about an hour', '⏱️'), ('13', 'chapters', '📚')], 'COPY THE SHAPE'))
  shots[1] = Shot(graphic='chat', payload=LONG.NOTES_CHAT)
  shots[2] = None
  shots[3] = None
 elif tag == 'facts-voice':
  shots[0] = LONG.book('tinnitus')
  shots[1] = Shot(graphic='lesson', payload=('problem', '7 of 13 claims', 'wrong or overstated', None, None, 'MY FIRST DRAFT'))
  shots[2] = None
  shots[3] = Shot(graphic='ratio', payload=([('The draft', 5, 'roughly half', 'wrong'), ('The studies', (1,2), 'one in ten to one in five', 'right')], 'ONE CLAIM, CHECKED'))
  shots[4] = None
  shots[6] = Shot(graphic='logos', payload=([LONG.L('kokoro', 'Kokoro')], 'LOCAL AI NARRATION'))
  shots[7] = Shot(graphic='lesson', payload=('problem', 'Tinnitus', 'the voice pronounced it wrong', None, None, 'A STORE REVIEW'))
  shots[8] = Shot(graphic='steps', payload=([('The text', '📝'), ('Its facts', '🔎'), ('Pronunciation', '🎙️')], 'CHECK BEFORE RECORDING', None, True))
 else:
  shots[0] = Shot(graphic='diff', payload=LONG.SUBTITLES, verdict=('wrong', 'Rejected'), verdict_at=0.85)
  shots[3] = Shot(graphic='steps', payload=([('AI voice rules', '🎙️'), ('Matching cover text', '📕'), ('Required files', '📁')], 'EACH STORE IS DIFFERENT', None, True))
 # A held shot always follows a complete picture in this new edit.
 assert shots[0] is not None
 intro_shot = Shot(graphic='logos', payload=(LONG.SHELF[0], 'AI AUDIOBOOKS - WITHOUT COPYING'), together=True)
 return [INTRO] + sentences, [intro_shot] + shots, [0.35] + gaps

# These expose the default Short to the existing static script checks.
CHECK_TAG = os.environ.get('OKTAI_SHORT_TAG', 'topic-book')
TITLE = PLANS[CHECK_TAG][0]
SENTENCES, SHOTS, GAPS = lines(CHECK_TAG)
PICKUPS = []

def main():
 args = sys.argv[1:]
 tags = list(PLANS) if not args or args[0] == 'all' else args
 for tag in tags:
  sentences, shots, gaps = lines(tag)
  out, duration = build_short(sentences, shots, NAME, face=[], hook=None, last=None,
      gap=gaps, opener_holds=True, emblem='microphone', window=None,
      pins={**LONG.PINS, **INTRO_PIN}, drops=LONG.DROPS, tag=tag, free=True)
  out.with_suffix('.txt').write_text(PLANS[tag][0] + '\n\n' + '\n'.join(' '.join(s) for s in sentences) + '\n\nFull video: https://www.youtube.com/watch?v=pqJk3qrD45Y\nFree audiobook planner: https://oktayshakirov.com/prompts/ai-audiobook-planner/\n')
  print('RENDERED', tag, str(out), round(duration, 3), flush=True)

if __name__ == '__main__':
 main()
