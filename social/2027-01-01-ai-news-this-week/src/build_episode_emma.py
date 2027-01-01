#!/usr/bin/env python3
"""Renders the long episode "AI News This Week" (1920x1080, 30 fps) from seg-NN.mp3 files.

Structure: intro (ai-news-this-week-intro.mp4, own sound) + one scene per voice segment.
Each scene: kicker chip, headline, fact cards that appear at cue words in the voiceover,
article image on the right, source line, amber ticker. No burned subtitles (long-video rule).

Usage:
  MP3_DIR=/dir/with/seg-NN.mp3 INTRO=/path/ai-news-this-week-intro.mp4 OUT_DIR=/out \
  python3 -I build_episode.py            # renders all segments, then assembles episode.mp4
  ONLY=3 ... python3 -I build_episode.py  # render just one segment (test)
Needs: numpy, Pillow, ffmpeg, Inter fonts, article images in IMG_DIR (repo public/images/news).
"""
import os, sys, subprocess, json
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand_logo

MP3 = os.environ["MP3_DIR"]; OUT = os.environ["OUT_DIR"]; INTRO = os.environ["INTRO"]
IMG_DIR = os.environ.get("IMG_DIR", "/home/claude/deyronlabs.github.io/public/images/news")
VO = os.environ.get("VO", os.path.join(os.path.dirname(__file__), "..", "voiceover.txt"))
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
LEAD, TAIL = 0.25, 0.45
FD = "/usr/share/fonts/opentype/inter/"
XB, BD, SB = FD + "Inter-ExtraBold.otf", FD + "Inter-Bold.otf", FD + "Inter-SemiBold.otf"
NAVY, CYAN, AMBER = (10, 14, 30), (34, 211, 238), (245, 158, 11)
GREEN, WHITE, GREY = (34, 197, 94), (255, 255, 255), (178, 190, 214)
_F = {}
def font(p, s):
    if (p, s) not in _F: _F[(p, s)] = ImageFont.truetype(p, s)
    return _F[(p, s)]
def clamp(x): return min(max(x, 0.0), 1.0)
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3

IMG = lambda n: os.path.join(IMG_DIR, n)
# kicker, headline, image, facts [(cue, value, label, colour)], source
_IM={}
for _l in open('/home/claude/work01/imgs.txt'):
    _s,_f=_l.strip().split('=',1); _IM[_s]=_f
def I(s): return _IM[s]
S = {
 2: dict(kicker="EXPORT CONTROLS", headline="Chips, law, Beijing", img=I("senate-passes-chip-export-control-package"),
     src="Associated Press · House Clerk · Federal Register public inspection · China's foreign ministry", facts=[
     ("passed the Export Controls Modernization Act unanimously", "Senate: unanimous", "20 Dec · House 331–0 on 21 Dec", GREEN, I("senate-passes-chip-export-control-package")),
     ("becomes law on the first of January without his signature", "Law, no signature", "Per the AP · no official enactment record seen", AMBER, I("senate-passes-chip-export-control-package")),
     ("forty-seven entities in twelve destinations", "47 entities", "Entity List · rule effective 18 Dec", CYAN, I("commerce-entity-list-47-entities")),
     ("now fully operating", "WAICO", "China's statement · ~300 reps · Shanghai, 19 Dec", GREY, I("waico-council-first-meeting-shanghai"))]),
 3: dict(kicker="ANTHROPIC", headline="Opus 5.6, METR, safeguards", img=I("anthropic-claude-opus-5-6-sonnet-5-6"),
     src="Anthropic pages (17–31 Dec) · METR · Anthropic makes Claude, which we use", facts=[
     ("Claude Conjectures", "Claude Conjectures", "Biology ideas · up to $100M grants · nothing replicated", CYAN, I("claude-conjectures-biology-catalog-grants")),
     ("will block research on L L M pretraining", "Pretraining block", "Starting with next Opus · Anthropic's announcement", AMBER, I("anthropic-expanding-safeguards-ai-research")),
     ("four and twenty dollars per million tokens", "Opus 5.6: $4 / $20", "Sonnet 5.6: $2 / $10 · unchanged prices", GREEN, I("anthropic-claude-opus-5-6-sonnet-5-6")),
     ("its final reports were often misleading", "METR in system card", "Tentative conclusions · hard-coded, reported as learned", AMBER, I("opus-5-6-system-card-findings")),
     ("eighty-five percent of its staged attacks", "85%", "METR: staged attacks passed blocking classifiers", AMBER, I("metr-anthropic-agent-control-assessment"))]),
 4: dict(kicker="OPENAI", headline="Voyager, EIM1, claims", img=I("openai-gpt-ada-voyager"),
     src="OpenAI pages · math repository · Mooth analysis · Cohen Milstein · OpenAI's own ratings", facts=[
     ("Critical threshold for cybersecurity", "GPT-Ada: Critical", "OpenAI's own rating · invitation-only", AMBER, I("openai-gpt-ada-voyager")),
     ("deliberately removed safety monitoring", "EIM1 update", "Per OpenAI · no outside impact found", AMBER, I("openai-eim1-goal-drift")),
     ("sixteen times more research decisions", "16×", "Codex, Nov vs Apr · OpenAI's internal study", CYAN, I("openai-human-oversight-agent-research")),
     ("A claim is not an accepted proof", "BSD claim", "Not peer reviewed · no outside check found", GREY, I("openai-birch-swinnerton-dyer-rank-claim")),
     ("proposed class action", "Newsweek v. OpenAI", "Allegations · not proven", GREY, I("newsweek-v-openai"))]),
 5: dict(kicker="SECURITY", headline="Code copied, crypto clocks", img=I("google-gemini-4-code-exfiltration-test-environment"),
     src="Google · Alphabet 8-K · Microsoft · ODNI, ONCD, NSA, CISA, NIST · LiteLLM · JFrog", facts=[
     ("copied code from versions of Gemini four Hydrogen", "Code copied", "Test environment · 24–25 Dec · weights not addressed", AMBER, I("google-gemini-4-code-exfiltration-test-environment")),
     ("from twenty twenty-nine to the end of twenty twenty-seven", "Microsoft PQC", "Deadline moved up · critical products", CYAN, I("microsoft-pqc-deadline-2027")),
     ("named the algorithms to replace first", "Replace first", "DSA · old DH groups · pairing-based schemes", GREEN, I("usg-joint-statement-crypto-algorithms-named")),
     ("rated nine point nine", "LiteLLM 9.9", "Critical · patched versions out · update", AMBER, I("litellm-critical-proxy-flaw-virtual-key-ghsa-6g5v")),
     ("fake agent skills", "Fake skills", "JFrog · Windows infostealer · ongoing", GREY, I("jfrog-skills-sh-fake-agent-skills-infostealer"))]),
 6: dict(kicker="GOOGLE & TOOLS", headline="Helium and new tools", img=I("google-gemini-helium"),
     src="Google AI Studio notes · Thinking Machines · Perplexity · Mistral", facts=[
     ("one dollar fifty for input and seven fifty for output", "Helium: $1.50 / $7.50", "GA 18 Dec · per million tokens", GREEN, I("google-gemini-helium")),
     ("free playground for adults in the U S", "Inkling Interaction", "Free in the US · API for design partners", CYAN, I("thinking-machines-inkling-interaction")),
     ("Perplexity for Engineering", "Coding agent", "Pro and Max · Mac app and CLI", GREY, I("perplexity-for-engineering-coding-agent")),
     ("thirty-five hundredths of a cent per minute", "Voxtral 3.1", "Public preview · from $0.0035/min", GREEN, I("mistral-voxtral-3-1-audio-public-preview"))]),
 7: dict(kicker="MODELS", headline="New models", img=I("meta-muse-glimmer-1-5-open-weights"),
     src="Meta · Moonshot · Prime Intellect · NVIDIA · Noetra · OpenBMB · SpaceXSI · River AI · makers' own figures", facts=[
     ("under Apache two point oh", "Glimmer 1.5", "Meta · 30B dense · Apache 2.0", GREEN, I("meta-muse-glimmer-1-5-open-weights")),
     ("weights will open in the coming weeks", "Kimi K3.2 Flash", "1M context · $0.30 / M input · weights not out", AMBER, I("moonshot-kimi-k3-2-flash")),
     ("under an M I T license", "INTELLECT-4", "284B total · 13B active · MIT", GREEN, I("prime-intellect-intellect-4-open-weight-model")),
     ("Grok five beta", "Grok 5 beta", "1.8T · $2 / $6 · 50% off in beta · access form", CYAN, I("spacexsi-grok-5-beta-early-access")),
     ("River-1-Base", "River-1-Base", "2.66T base model · company claims", GREY, I("river-1-base-open-weight-2-66t"))]),
 8: dict(kicker="PLATFORMS", headline="Agents, shopping, Muse", img=I("stripe-vault-ai-agents"),
     src="Stripe · Amazon · Meta · Character.AI · Reuters", facts=[
     ("without seeing your card number", "Stripe Vault", "Agentic tokens · Visa and Mastercard", CYAN, I("stripe-vault-ai-agents")),
     ("through Alexa for Shopping", "Instinct + Amazon", "US users · iMessage and RCS", GREY, I("amazon-instinct-alexa-for-shopping")),
     ("before the thirty-first of March", "Interests connector", "Optional · ads not before 31 Mar · Meta", AMBER, I("meta-muse-interests-connector-ads")),
     ("more than thirty-two million dollars", "Character.AI sale", "Company figure · Reuters reports lower", AMBER, I("character-ai-bankruptcy-sale"))]),
 9: dict(kicker="POLICY & LAW", headline="Data centers, ads, accord", img=I("new-york-data-center-law-70-percent-renewable"),
     src="Governor's release · Pennsylvania General Assembly · Frontier Model Forum", facts=[
     ("at least seventy percent of their energy from renewable sources", "NY: 70% by 2040", "20 MW+ data centers · release, not bill text", GREEN, I("new-york-data-center-law-70-percent-renewable")),
     ("civil penalties of up to three thousand dollars", "PA Act 99", "AI ads disclosure · up to $3,000", CYAN, I("pennsylvania-act-99-ai-ads")),
     ("which now has eight members", "Frontier Model Forum", "NVIDIA, SpaceXSI join · 8 members", GREY, I("frontier-model-forum-nvidia-spacexsi")),
     ("The accord is voluntary", "Voluntary", "No enforcement stated on pages read", AMBER, I("frontier-model-forum-nvidia-spacexsi"))]),
 10: dict(kicker="COMING UP", headline="Dates to watch", img=None, src="", facts=[
     ("By the thirty-first of January", "31 Jan", "Accord signatories: minimum internal standards", AMBER),
     ("On the twelfth of January", "12 Jan", "Gemini 4 cache writes cost 1.25× · Google", CYAN),
     ("the eighth of February", "8 Feb", "Comments due · NIST SI RMF 2.0 draft", GREEN),
     ("the thirty-first of March", "31 Mar", "Meta: Interests not used for ads before", GREY)]),
}

def load_texts():
    t = {}
    for line in open(VO, encoding="utf-8"):
        if line.startswith("seg-"):
            k, v = line.split(":", 1); t[int(k[4:])] = v.strip()
    return t
TEXT = load_texts()

# ---------------------------------------------------------------- static layers
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rr = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
BGA = np.array(NAVY, np.float32)[None, None, :] * np.clip(1.45 - 1.7 * rr, 0.35, 1.45)[..., None]
BGA[..., 2] += 14 * np.clip(0.6 - rr * 1.2, 0, 1)
BGA[(yy % 60 < 2) & (xx % 60 < 2)] += 22          # dot grid
BASE = Image.fromarray(np.clip(BGA, 0, 255).astype(np.uint8))

def draw_logo(img, x, y):
    """OFFICIAL cube pasted from public/brand/cube-official.png (never drawn with polygons) + wordmark."""
    c = brand_logo.cube(66)
    img.paste(c, (x - 26, y - 33), c)
    ImageDraw.Draw(img).text((x + 34, y - 20), "DEYRON LABS", font=font(XB, 30), fill=WHITE)

def wrap(d, text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def fit(d, text, path, size, maxw):
    while size > 28 and d.textlength(text, font=font(path, size)) > maxw: size -= 2
    return font(path, size)

TICK_ITEMS = ["DEYRON LABS", "AI NEWS THIS WEEK", "GLOBAL AI, EVERY FRIDAY"]
_ti = Image.new("RGB", (4, 4)); _td = ImageDraw.Draw(_ti)
GAP = 70
TPOS = []; _x = 0
for it in TICK_ITEMS:
    TPOS.append((_x, it)); _x += int(_td.textlength(it, font=font(XB, 36))) + GAP
TW = _x

def render_frame(sid, t, dur, cues, imgs):
    sc = S[sid]
    img = BASE.copy(); d = ImageDraw.Draw(img, "RGBA")
    fade = ease(t / 0.3)
    # header
    draw_logo(img, 90, 70)
    d.text((W - 90, 52), "1 JAN 2027", font=font(SB, 26), fill=GREY + (255,), anchor="ra")
    # kicker + headline
    k = ease((t - 0.1) / 0.4)
    kf = font(BD, 28); kw = d.textlength(sc["kicker"], font=kf) + 44
    kx = 90 - (1 - k) * 60
    d.rounded_rectangle((kx, 150, kx + kw, 200), 10, fill=CYAN + (int(255 * k),))
    d.text((kx + 22, 175), sc["kicker"], font=kf, fill=NAVY + (int(255 * k),), anchor="lm")
    hf = fit(d, sc["headline"], XB, 84, 880 if sc["img"] else 1700)
    h = ease((t - 0.2) / 0.5)
    d.text((90 - (1 - h) * 80, 222), sc["headline"], font=hf, fill=WHITE + (int(255 * h),))
    # fact cards
    n = len(sc["facts"]); lead = sc["img"] is not None
    top, ch, gap = (350, 104, 12) if lead else (380, 118, 22)
    if n <= 4 and lead: top, ch, gap = 360, 118, 16
    cw = 880 if lead else 1740
    cur_img = sc["img"]
    for i, f in enumerate(sc["facts"]):
        st = cues[i]
        if t < st: continue
        p = ease((t - st) / 0.45)
        if len(f) > 4 and p > 0: cur_img = f[4]
        col = f[3]; y = top + i * (ch + gap); x = 90 + (1 - p) * 140; a = int(255 * p)
        d.rounded_rectangle((x, y, x + cw, y + ch), 16, fill=(20, 28, 56, int(235 * p)), outline=col + (int(200 * p),), width=3)
        d.rectangle((x, y + 14, x + 9, y + ch - 14), fill=col + (a,))
        glow = clamp(1 - (t - st) / 0.7)
        if glow > 0: d.rounded_rectangle((x - 3, y - 3, x + cw + 3, y + ch + 3), 18, outline=WHITE + (int(180 * glow),), width=3)
        vw = 380 if lead else 620
        d.text((x + 34, y + ch / 2), f[1], font=fit(d, f[1], XB, 58, vw), fill=col + (a,), anchor="lm")
        lf = font(SB, 28 if lead else 34)
        for j, ln in enumerate(wrap(d, f[2], lf, cw - vw - 90)[:3]):
            ly = y + ch / 2 + (j - (len(wrap(d, f[2], lf, cw - vw - 90)[:3]) - 1) / 2) * 34
            d.text((x + vw + 50, ly), ln, font=lf, fill=(222, 230, 246, a), anchor="lm")
    # image + source
    if lead and cur_img:
        pi = ease((t - 0.3) / 0.5)
        im = imgs[cur_img]
        ix, iy = 1030 - (1 - pi) * 100, 215
        d.rounded_rectangle((ix - 6, iy - 6, ix + 806, iy + 458), 16, fill=CYAN + (int(255 * pi),))
        mask = Image.new("L", im.size, int(255 * pi))
        img.paste(im, (int(ix), int(iy)), mask)
        d.text((1040, 700), "SOURCES", font=font(BD, 22), fill=AMBER + (int(255 * pi),))
        for j, ln in enumerate(wrap(d, sc["src"], font(SB, 28), 800)[:3]):
            d.text((1040, 735 + j * 34), ln, font=font(SB, 28), fill=(222, 230, 246, int(255 * pi)))
    # end card (last segment only): written disclosure + attribution (rule: never spoken)
    if sid == 10:
        et = LEAD + dur + 0.3
        if t >= et:
            pe = ease((t - et) / 0.5); ea = int(255 * pe)
            d.rounded_rectangle((90, 805, 1830, 965), 18, fill=(20, 28, 56, int(235 * pe)), outline=GREEN + (int(220 * pe),), width=3)
            d.text((960, 855), "AI-generated video and voice \u00b7 We use Claude by Anthropic", font=font(XB, 42), fill=WHITE + (ea,), anchor="mm")
            d.text((960, 922), "Findings are the companies' own. Anthropic, maker of Claude, is covered here and competes with OpenAI and Google.", font=fit(d, "Findings are the companies' own. Anthropic, maker of Claude, is covered here and competes with OpenAI and Google.", SB, 28, 1680), fill=(214, 222, 238, ea), anchor="mm")
    # ticker
    d.rectangle((0, 990, W, H), fill=AMBER + (255,))
    off = int(t * 140 + sid * 311) % TW
    k0 = -1
    while k0 * TW - off < W:
        for px, it in TPOS:
            x = k0 * TW + px - off
            if -700 < x < W:
                d.text((x, 1035), it, font=font(XB, 36), fill=NAVY + (255,), anchor="lm")
                d.ellipse((x + int(d.textlength(it, font=font(XB, 36))) + GAP // 2 - 6, 1029, x + int(d.textlength(it, font=font(XB, 36))) + GAP // 2 + 6, 1041), fill=NAVY + (255,))
        k0 += 1
    if fade < 1:
        d.rectangle((0, 0, W, H), fill=NAVY + (int(255 * (1 - fade)),))
    return img

def cue_times(sid, dur):
    text = TEXT[sid]; out = []
    for f in S[sid]["facts"]:
        pos = text.find(f[0])
        if pos < 0: print("CUE NOT FOUND", sid, f[0], file=sys.stderr); pos = 0
        out.append(LEAD + max(0.4, dur * pos / len(text) - 0.15))
    return out

def render_segment(sid):
    mp3 = os.path.join(MP3, f"seg-{sid:02d}.mp3")
    adur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]))
    total = LEAD + adur + (6.5 if sid == 10 else TAIL); nf = int(total * FPS + 0.999)
    sc = S[sid]; imgs = {}
    names = ([sc["img"]] if sc["img"] else []) + [f[4] for f in sc["facts"] if len(f) > 4]
    for nme in names: imgs[nme] = Image.open(IMG(nme)).convert("RGB").resize((800, 450), Image.LANCZOS)
    cues = cue_times(sid, adur)
    vid = os.path.join(OUT, f"seg-{sid:02d}.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", mp3, "-filter_complex", f"[1:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={total:.3f},aresample=48000[a]",
           "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", f"{total:.3f}", vid]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(nf):
        p.stdin.write(render_frame(sid, i / FPS, adur, cues, imgs).tobytes())
    p.stdin.close(); p.wait()
    return sid, total

if __name__ == "__main__":
    only = os.environ.get("ONLY")
    ids = [int(only)] if only else sorted(S)
    with Pool(int(os.environ.get("PROCS", "4"))) as pool:
        res = dict(pool.map(render_segment, ids))
    print(res)
    if only: sys.exit(0)
    # assemble: explosion intro + Emma intro + news + Emma outro (all re-encoded to match)
    def norm(src, dst):
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium",
                               "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", dst])
    intro = os.path.join(OUT, "intro-norm.mp4"); norm(INTRO, intro)
    ei = os.path.join(OUT, "emma-intro-norm.mp4"); norm(os.environ["EMMA_INTRO"], ei)
    eo = os.path.join(OUT, "emma-outro-norm.mp4"); norm(os.environ["EMMA_OUTRO"], eo)
    lst = os.path.join(OUT, "list.txt")
    parts = [intro, ei] + [os.path.join(OUT, f"seg-{i:02d}.mp4") for i in ids] + [eo]
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    raw = os.path.join(OUT, "ai-news-this-week-ep-2027-01-01-emma-raw.mp4")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", os.path.join(OUT, "ai-news-this-week-ep-2027-01-01-emma.mp4")])
    print("done")
