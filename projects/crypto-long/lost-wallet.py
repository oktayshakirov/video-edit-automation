"""If you lose your crypto wallet, where do your coins go?"""
from pathlib import Path
import os
import shutil
import video_automation
from video_automation.core.brand import CRYPTO
from video_automation.crypto.shots import Shot
from video_automation.longform import Meta, Section, render_long
from video_automation.longform.openers import Search

SOURCE_POST = "how-to-store-crypto"
DEMAND = "Cyber Scrilla, Do You NEED a Cold Wallet? 327k, 16.3x; related wallet demand."
COVER_STYLE = "text"
VOICE = "mia"
repo = Path(video_automation.__file__).resolve().parents[1]
assets = repo / "assets"
photos = assets / "crypto/hardware-wallet"
workspace = Path(os.environ.get("VIDEO_OUTPUT_DIR", Path.home() / "Desktop")).resolve()
panels = assets / "crypto/lost-wallet"
out = workspace
TITLE = "If You Lose Your Crypto Wallet, Where Do Your Coins Go?"
URL = "https://thecrypto.wiki/posts/how-to-store-crypto"

def panel(name):
    return Shot(image=panels / (name + ".png"), zoom=1.0, aspect=16/9)

def grid(title, rows):
    return Shot(graphic="grid", ground="grid", payload=(rows, title))

def steps(title, labels):
    return Shot(graphic="steps", ground="grid", payload=(labels, title))

def photo(name, caption):
    return Shot(image=(panels if name in ("coldcard-dark.jpg","trezor-confirm.jpg") else photos) / name, window=("player", caption))

SECTIONS = [
    Section(title=TITLE, card=False, sentences=[
        ("If you lose your crypto wallet, where do your coins go?",),
        ("Imagine a hardware wallet slipping out of your pocket on the train.",),
        ("That evening, you look up the Bitcoin address on a block explorer. There's the payment you received on Monday, exactly where you remember it.",),
        ("You can see it from any computer. Try to spend it, though, and one missing piece suddenly matters.",),
    ], shots=[Shot(image=photos/"ledger-hand.jpg", isolate=0.65), photo("ledger-cable.jpg", "A hardware wallet"), panel("receipt"), panel("sign")]),
    Section(title="What did you lose?", kicker="THE DEVICE", sentences=[
        ("When someone paid you on Monday, the network recorded a transaction. Part of that transaction says what it will take to spend the bitcoin you received.",),
        ("In a typical single-key wallet, the next payment needs a signature that matches your key. Your hardware wallet makes that signature when you approve the payment.",),
        ("Here on the screen, the device asks you to confirm the send. Without that confirmation and signature, there's nothing for the network to accept.",),
        ("Losing the device sends no message to Bitcoin. There's no payment to reverse, and nobody gets the coins just by finding your address.",),
    ], shots=[Shot(clip=panels/"monday-ledger.mp4"), Shot(clip=panels/"approve-signature.mp4"), photo("trezor-confirm.jpg","Confirmation on a Trezor Model T"), panel("receipt")]),
    Section(title="What do the words restore?", kicker="THE BACKUP", sentences=[
        ("Back when you set up the wallet, it gave you a list of recovery words. Here's the odd part. Those words existed before Monday's payment.",),
        ("A paper backup could spend years in a drawer. It could never have recorded that payment. So how can a replacement wallet find it?",),
        ("On a compatible device, the words in their original order reproduce the secret that your wallet used to generate its keys.",),
        ("With the same account settings, the replacement derives the same addresses and checks their history. Monday's payment shows up without anyone sending it again.",),
        ("But if you set an extra passphrase, every character matters. With the right words and a different passphrase, you can open a different wallet that looks perfectly valid and empty.",),
        ("The old device's unlock code was a local lock. It can't stand in for those words or that extra passphrase on another device.",),
    ], shots=[panel("backup"), photo("coldcard-dark.jpg","A replacement can use a compatible backup"), panel("backup"), panel("receipt"), panel("fork"), photo("coldcard-keyboard.jpg","The PIN unlocks this device")]),
    Section(title="Who can restore access?", kicker="THE RECOVERY", sentences=[
        ("Now suppose the drawer is empty too. If every usable copy of your key and its backup is gone, the public record can still show the funds.",),
        ("Showing a receipt proves the payment happened. It gives you no way to sign the next one. A wallet maker can't issue a fresh key that Bitcoin will accept for the old payment.",),
        ("That's also why a person offering to recover the wallet over chat should never receive your backup words. Someone with the complete backup can recreate your signing power.",),
        ("Lost your exchange login? The company holds the keys. It can verify your identity to restore account access.",),
        ("This is an explanation of wallet security, not financial advice.",),
        ("Back on the train, the missing device changed who could sign. The payment itself stayed put. Recovery depends on who still holds a working way to sign for it.",),
    ], shots=[panel("receipt"),panel("sign"),panel("backup"),grid("WHO HOLDS THE KEYS?",[("Self-custody","You hold the keys","🔑"),("Exchange account","Provider holds them","🏦")]),Shot(clip=assets/"stock/stills/coldcard-dark-5ad10b5254.mp4",payload=("","This is not financial advice.")),photo("ledger-laptop.jpg","A wallet signs the next payment")]),
]
META = Meta(title=TITLE, url=URL, hook="A lost device and a lost signing key have different consequences.",summary="Follow a Bitcoin payment through a lost hardware wallet, a restored backup, and an exchange login.",cta="Compare wallet types and backup practices in the storage guide: "+URL,tags=["lost crypto wallet","wallet recovery","hardware wallet","seed phrase","Bitcoin"],credits=["Device photos adapted from Wikimedia Commons: Motokoka and Roderart (CC BY-SA 4.0), Tony Webster (CC BY 2.0), Gareth Halfacree (CC BY-SA 2.0), FlippyFlink (CC0).","Monday’s payment is an illustrative example. Cover art is an AI-generated illustration.", "Passphrase example: https://trezor.io/guides/backups-recovery/advanced-wallets/what-is-a-passphrase"])
if __name__ == "__main__":
    workspace.mkdir(parents=True, exist_ok=True)
    render_long(SECTIONS, out/"lost-wallet-long.mp4",workspace/".lost-wallet-long-work",brand=CRYPTO,meta=META,voice=VOICE,opener=Search("lost crypto wallet?"),emphasis=[],endcard=assets/"stock/videos/subscribe/4928934.mp4")
    shutil.copyfile(panels / "lost-wallet-long-thumb.jpg", out / "lost-wallet-long-thumb.jpg")
