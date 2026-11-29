"""A single recovery puzzle, told through a paper backup and a later deposit."""
from pathlib import Path
import os
import shutil
import video_automation
from video_automation.crypto.build import render_crypto_short
from video_automation.crypto.shots import Shot
from video_automation.longform.openers import Search

SOURCE_POST = "how-to-store-crypto"
DEMAND = "Cyber Scrilla, Do You NEED a Cold Wallet? 327k, 16.3x; related wallet demand."
COVER_STYLE = "text"
VOICE = "mia"
workspace = Path(os.environ.get("VIDEO_OUTPUT_DIR", Path.home() / "Desktop")).resolve()
assets = Path(video_automation.__file__).resolve().parents[1]/"assets"
TITLE = "How Can an Old Wallet Backup Find Bitcoin You Received Yesterday?"
SENTENCES = [
    ("How can an old wallet backup find bitcoin you received yesterday?",),
    ("You wrote the words on paper last winter.", "Yesterday's payment came months later."),
    ("Lose the hardware wallet today, and that paper still knows nothing about the payment.",),
    ("The words rebuild your keys in a compatible wallet,", "with the same extra passphrase if you used one."),
    ("The wallet finds your address again,", "then reads the payment from the blockchain.", "Nobody has to send it twice."),
    ("The paper saved the way back to your keys.", "The network kept the receipt."),
]
GAPS = [0.95,0.5,0.6,0.7,0.6,0.7]
def panel(name):
    return Shot(image=assets/"crypto/lost-wallet"/(name+"-vertical.png"),zoom=1.01,aspect=9/16)
SHOTS = [panel("backup"),Shot(image=assets/"crypto/lost-wallet/receipt.png",aspect=16/9,window=("player","Yesterday's payment")),Shot(image=assets/"crypto/lost-wallet/coldcard-dark.jpg",window=("player","Hardware wallet")), Shot(graphic="steps",ground="grid",payload=(["Backup words","Passphrase if used","Same keys"],"WHAT COMES BACK")),panel("receipt") ,Shot(image=assets/"crypto/lost-wallet/explorer.jpg",aspect=16/9,window=("browser","mempool.space"))]
if __name__ == "__main__":
    workspace.mkdir(parents=True, exist_ok=True)
    render_crypto_short(SENTENCES,SHOTS,workspace/"lost-wallet-short.mp4",workspace/".lost-wallet-short-work",voice=VOICE,gap=GAPS,opener=Search("Can paper remember a payment?", centre_y=0.76),opener_holds=True)
    for item in ("wallet-short-cover.jpg", "lost-wallet-short.md"):
        shutil.copyfile(assets / "crypto/lost-wallet" / item, workspace / item)
