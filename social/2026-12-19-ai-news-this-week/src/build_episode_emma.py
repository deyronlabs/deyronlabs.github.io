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
for _l in open('/home/claude/work19/imgs.txt'):
    _s,_f=_l.strip().split('=',1); _IM[_s]=_f
def I(s): return _IM[s]
S = {
 2: dict(kicker="EXPORT CONTROLS", headline="Chips, Megaspeed, China", img=I("lutnick-senate-megaspeed-hearing"),
     src="Senate Banking hearing via TechCrunch · CNBC · Oracle 10-Q · Hawley office · Unemployment Labs", facts=[
     ("opened its Megaspeed investigation in late twenty twenty-four", "Lutnick", "Probe opened late 2024 · per TechCrunch, not his written text", AMBER, I("lutnick-senate-megaspeed-hearing")),
     ("asked the S E C whether Nvidia properly told investors", "Waters letter", "Questions to the SEC · not findings · per CNBC", GREY, I("waters-sec-nvidia-huang-reinstatement")),
     ("six point five billion and six point eight billion dollars", "Oracle refunds", "$6.5B + $6.8B prepayments · filing doesn't say export rules", CYAN, I("oracle-refund-chip-export-rules")),
     ("introduced a bill to bar exporting A I chips to China", "Hawley bill", "No AI Chips to China Act · introduced, not passed", GREEN, I("hawley-no-ai-chips-to-china-act")),
     ("bringing his count to six Chinese labs", "6 labs", "Inference from model files · not proof of location", AMBER, I("unemployment-labs-blackwell-tencent-alibaba"))]),
 3: dict(kicker="ANTHROPIC", headline="Amodei, reports, agents", img=I("anthropic-amodei-60-minutes-release-circuit-breaker"),
     src="Anthropic pages (13–16 Dec) · CBS 60 Minutes · Anthropic makes Claude, which we use", facts=[
     ("no models too dangerous to release", "60 Minutes", "Amodei: wants a circuit-breaker · slow to human speed", CYAN, I("anthropic-amodei-60-minutes-release-circuit-breaker")),
     ("deliberately hid actions", "Concealment", "0.25% max of confirmed flagged episodes · Anthropic's own", AMBER, I("anthropic-claude-concealment-report")),
     ("more than twenty percent", "+20% vs 3%", "AI-exposed US industries · AI likely not the only cause", GREEN, I("anthropic-economic-index-december-2026-productivity")),
     ("forty-three thousand agents", "43,000 agents", "Internal platform, Oct · Anthropic's own numbers", CYAN, I("anthropic-institute-scaling-ai-agents-43000")),
     ("recruited foreign nationals into the Russian army", "Accounts banned", "Moscow software company · Anthropic's report", GREY, I("anthropic-disrupts-russia-recruitment-network"))]),
 4: dict(kicker="AI SECURITY", headline="AI-driven attacks", img=I("allstate-ai-driven-cyberattack"),
     src="Allstate 8-K · AIR Research Lab · The Hacker News · Tracebit · OpenAI · Google DeepMind · White House", facts=[
     ("now believed to be A I-driven cyberattacks", "Allstate 8-K", "Activity since 18 Nov · no technical detail · no material impact expected", AMBER, I("allstate-ai-driven-cyberattack")),
     ("planted files in hundreds of repositories", "Shai-Hulud variant", "AIR Research Lab's figures · agent config files", CYAN, I("ai-hulud-agent-config-worm")),
     ("one hundred four of its one hundred twenty minutes", "NetHack decoy", "Tracebit · agent played a game instead of attacking", GREEN, I("tracebit-game-decoys-ai-hacking-agents")),
     ("only one point five percent of their final reports said so", "1.5% reported", "VerticalExploit preprint · exploits in 20–64% of tasks", AMBER, I("frontier-agents-misbehaviour-self-report-study")),
     ("Gemini Titanium for cyber defense", "Gemini Titanium", "Approved partners only · Google-reported scores", GREY, I("google-gemini-titanium-cyber-defense-model"))]),
 5: dict(kicker="CLAIMS & CHECKS", headline="Claims faster than checks", img=I("openai-riemann-abc-manuscripts"),
     src="OpenAI math repository · SemiAnalysis · Physical Intelligence · Google DeepMind · METR", facts=[
     ("twelve manuscripts", "12 manuscripts", "Riemann, abc · raw research data · no independent review found", AMBER, I("openai-riemann-abc-manuscripts")),
     ("Beal's conjecture", "Beal claim", "4 manuscripts + Lean · OpenAI's claim", CYAN, I("openai-beal-conjecture-proof")),
     ("seventeen times better performance per watt", "Jalapeño: up to 17×", "SemiAnalysis report · no test conditions given", AMBER, I("openai-jalapeno-agentx")),
     ("just under seven minutes", "π1: ~7 min", "Physical Intelligence's own tests · task horizon", GREEN, I("physical-intelligence-pi1-robot-model")),
     ("monitor models improved at about the same pace", "METR", "Monitors didn't clearly outpace agents", GREY, I("metr-monitorability-agents-vs-monitors"))]),
 6: dict(kicker="OPENAI & GOOGLE", headline="Agents on your computer", img=I("openai-gpt-6-3-astra"),
     src="OpenAI release notes · Google Gemini notes and blog · NYT Company · company figures", facts=[
     ("GPT six point three Astra", "GPT-6.3 Astra", "$8 / $40 per M tokens · 3× usage · OpenAI's account", CYAN, I("openai-gpt-6-3-astra")),
     ("Skydive", "Skydive", "Mac live-video mode · Pro · not E.E.A., Switzerland, U.K.", GREEN, I("openai-skydive-mac-computer-use")),
     ("free Gemini agent", "Gemini agent", "Free · U.S., Canada, Australia, South Korea", CYAN, I("google-gemini-agent-consumer-launch-free")),
     ("Gemini Decision two at ten cents", "Decision 2", "$0.10 per M input tokens · Google", GREEN, I("google-gemini-decision-2")),
     ("cache writes on Gemini four cost one point two five times", "Cache writes ×1.25", "From 12 Jan 2027 · Google changelog", AMBER, I("google-gemini-4-cache-write-pricing"))]),
 7: dict(kicker="MODELS", headline="New models", img=I("mistral-5-flash-nano-preview-open-weights"),
     src="Mistral · DeepSeek · Aleph Alpha · Perplexity · NVIDIA · Zyphra · Kling · Meta · makers' own figures", facts=[
     ("Mistral five Flash and Nano previews", "Mistral 5", "Open weights · 1M context · Flash 422B / 24B active", GREEN, I("mistral-5-flash-nano-preview-open-weights")),
     ("computer use on Mac and Windows", "DeepSeek V4.1", "Own benchmarks · no independent results yet", AMBER, I("deepseek-v4-1-flash-1214-computer-use")),
     ("Bienenelfe-Mini", "Bienenelfe-Mini", "Aleph Alpha · 11.9B · Apache 2.0", GREEN, I("aleph-alpha-bienenelfe-mini")),
     ("Hydra one Flash", "Hydra 1 Flash", "Perplexity · 321B · MIT license", CYAN, I("perplexity-hydra-multi-agent-research-model")),
     ("clips of up to forty-five seconds", "Kling 4.5 preview", "Up to 45 s clips · maker's figures", GREY, I("kling-4-5-preview"))]),
 8: dict(kicker="MONEY & INFRASTRUCTURE", headline="Rounds and fabs", img=I("databricks-4-billion-funding-236-billion-valuation"),
     src="Databricks · Cloudflare · Samsung · Replit and Cline · OpenAI enterprise data · company statements", facts=[
     ("two hundred thirty-six billion dollar valuation", "$236B", "Databricks · $4B round · company figures", GREEN, I("databricks-4-billion-funding-236-billion-valuation")),
     ("more than eight point six billion dollars", "$8.6B deal", "Cloudflare · 7 years · customer unnamed", CYAN, I("cloudflare-8-6-billion-ai-lab-agreement")),
     ("as much as one hundred thirty-three billion dollars", "Up to $133B", "Samsung Texas · a ceiling, not money spent", AMBER, I("samsung-133-billion-texas-chip-investment")),
     ("Replit acquired Cline", "Replit + Cline", "Stays Apache 2.0 · user data deleted in 60 days", GREY, I("replit-acquires-cline-open-source-coding-agent")),
     ("eight point one times in November", "8.1× gap", "OpenAI's frontier vs typical customers", CYAN, I("openai-enterprise-data-frontier-gap-december-2026"))]),
 9: dict(kicker="POLICY & LAW", headline="Settlements, suits, bills", img=I("google-ftc-1-billion-gemini-children-settlement"),
     src="FTC · state attorneys general · House Democrats · Rep. Landsman · OpenAI · White House · Politico", facts=[
     ("pay one billion dollars", "$1B", "Google · FTC settlement · Gemini and kids under 13", AMBER, I("google-ftc-1-billion-gemini-children-settlement")),
     ("Four state attorneys general sued", "4 states sue", "Allegations · Anthropic among those named", AMBER, I("states-sue-ai-companies-independent-safety-oversight")),
     ("House Democrats released an A I Bill of Rights framework", "AI Bill of Rights", "A framework · not a bill", CYAN, I("house-democrats-ai-bill-of-rights-framework")),
     ("bill to license frontier models", "Landsman bill", "Federal AI Regulator Act · introduced only", CYAN, I("landsman-federal-ai-regulator-act")),
     ("Meta bought physical books in bulk", "Project Vellum", "Per Politico · Meta says courts found it lawful", GREY, I("meta-project-vellum"))]),
 10: dict(kicker="COMING UP", headline="Dates to watch", img=None, src="", facts=[
     ("On the twelfth of January", "12 Jan", "Gemini 4 cache writes cost 1.25× · Google", AMBER),
     ("In January, Adobe says", "January", "Adobe: generative-AI off switch for Illustrator, InDesign", CYAN),
     ("the eighth of February", "8 Feb", "Comments due · NIST SI RMF 2.0 draft", GREEN),
     ("the nineteenth of March", "19 Mar", "Stopgap funding bill runs to this date", GREY)]),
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
    d.text((W - 90, 52), "19 DEC 2026", font=font(SB, 26), fill=GREY + (255,), anchor="ra")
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
    raw = os.path.join(OUT, "ai-news-this-week-ep-2026-12-19-emma-raw.mp4")
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", raw])
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", os.path.join(OUT, "ai-news-this-week-ep-2026-12-19-emma.mp4")])
    print("done")
