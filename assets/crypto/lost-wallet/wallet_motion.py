"""Draw the two timed inserts for Monday's payment and the signature check."""
from functools import lru_cache
from math import sin, pi
from pathlib import Path
import subprocess
from PIL import Image, ImageDraw, ImageFont
W,H=1280,720
INK='#172d32'; GOLD='#ffbd54'; WHITE='#f8f4df'; MINT='#9de7be'
@lru_cache(None)
def font(n,heavy=False):
    name='DIN Condensed Bold.ttf' if heavy else 'Arial.ttf'
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+name,n)
def text(d,pos,string,size,fill,heavy=False,anchor='la'):
    d.text(pos,string,font=font(size,heavy),fill=fill,anchor=anchor)
def ease(t):
    x=max(0,min(1,t))
    return x*x*(3-2*x)
def sheet():
    return Image.new('RGB',(W,H),'#08171c')
def payment(t):
    im=sheet();d=ImageDraw.Draw(im)
    text(d,(120,78),'Monday’s Bitcoin payment',74,WHITE,True)
    # The book is always in frame. The one new entry slides into its ruled lines.
    d.rounded_rectangle((128,222,1152,584),22,fill='#47605a')
    d.rounded_rectangle((120,208,1144,568),22,fill='#e5e3c9')
    d.rectangle((159,208,175,568),fill='#b6b9a5')
    for y in (273,344,415,486):
        d.line((190,y,1108,y),fill='#b1b5a2',width=2)
    text(d,(215,235),'BITCOIN   /   PUBLIC LEDGER',24,INK,True)
    lift=round(44*(1-ease(t/.65)))
    d.rounded_rectangle((209,301+lift,1087,422+lift),12,fill='#163c40')
    text(d,(243,323+lift),'Received',48,WHITE,True)
    text(d,(1046,320+lift),'0.01 BTC',60,MINT,True,'ra')
    for y in (291,437,518):
        d.ellipse((142,y,155,y+13),fill='#555d52')
    if t>2.15:
        n=ease((t-2.15)/.45)
        x=round(237+(1-n)*50)
        text(d,(x,456),'Recorded by the network',39,INK,True)
        d.line((x,506,x+int(381*n),506),fill='#47876a',width=5)
    if t>4.4:
        d.rounded_rectangle((201,587,1072,654),16,fill='#263d40')
        text(d,(637,620),'To spend this output: prove control of the key',32,WHITE,anchor='mm')
    return im
def signing(t):
    im=Image.new('RGB',(W,H),'#100f1a');d=ImageDraw.Draw(im)
    text(d,(103,82),'Authorizing the next payment',68,WHITE,True)
    # Device outline and a dedicated, opaque signature plate.
    d.rounded_rectangle((105,213,494,534),46,fill='#4a4356',outline='#aa99ab',width=4)
    d.rounded_rectangle((137,244,462,410),18,fill='#172a32')
    text(d,(300,290),'SEND PAYMENT?',34,'#b6eedf',True,'mm')
    text(d,(300,350),'Confirm on device',25,'#d6dfdb',anchor='mm')
    approved=t>=6.25
    d.ellipse((271,437,332,498),fill=('#9de7be' if approved else '#262833'),outline='#c3babb',width=3)
    if approved:d.line([(286,466),(296,477),(317,451)],fill=INK,width=6)
    text(d,(300,573),'Hardware wallet',40,WHITE,True,'mm')
    d.rounded_rectangle((600,215,1174,532),24,fill='#221f32',outline='#524b69',width=3)
    text(d,(640,250),'SPENDING REQUIREMENT',25,'#c1b6d9',True)
    # Signature is named when the voice reaches that word; approval fills the receipt.
    if t>1.8:
        text(d,(640,305),'Signature',78,WHITE,True)
        d.line((642,396,642+int(296*ease((t-1.8)/.55)),396),fill=GOLD,width=7)
    if t>3.45:
        text(d,(642,440),'Must match your key',36,'#dbd4e4')
    if t>6.25:
        q=ease((t-6.25)/.7)
        d.line((494,473,494+int(102*q),473),fill=MINT,width=6)
        if q>.93:
            d.rounded_rectangle((605,563,1171,626),14,fill='#a6e7c4')
            text(d,(888,593),'Payment signed',36,INK,True,'mm')
    return im
def write(path,draw):
    cmd=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',str(path)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for i in range(315):p.stdin.write(draw(i/30).tobytes())
        p.stdin.close()
        if p.wait():raise RuntimeError('Video encoder failed')
if __name__=='__main__':
    import sys
    dest=Path(sys.argv[1])
    write(dest/'monday-ledger.mp4',payment)
    write(dest/'approve-signature.mp4',signing)
