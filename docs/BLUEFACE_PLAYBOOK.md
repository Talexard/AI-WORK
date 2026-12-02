# Blueface: what does numbers (and how the clipper uses it)

**Data:** 767 YouTube videos about Blueface, pulled from 11 searches on 2026-12-02 with `python -m viralclip.study`. Music videos are excluded. The raw tables are in [`studies/blueface_youtube_raw.md`](studies/blueface_youtube_raw.md) and the full list is in [`studies/blueface_youtube_videos.csv`](studies/blueface_youtube_videos.csv).

**Lift** compares a group's median views with the overall median of 44K. 2.0× means twice as many views as a typical video.

## Findings

### 1. Topics
| Topic | Lift | Takeaway |
|---|---|---|
| Other famous names (Drake, NLE, Crip Mac, Wack100, Jason Lee, Soulja) | **2.0×** | Name-drops travel. Put the name in the headline. |
| Beef, fights, face-offs | **1.8×** | e.g. *"Crip Mac sees Blueface face-to-face, things get heated"*: 1.4M views in 68s |
| Prison / jail / legal | **1.8×** | His prison stories and *"how he's holding up behind the prison walls"* (1.3M) |
| Emotional / vulnerable | **1.6×** | Rare, so few clips compete with it |
| Money | 1.4× | |
| Family (mom, dad, kids) | 1.3× | "mama" and "dad" are both high-lift words in titles |
| **Chrisean Rock / relationship** | **0.96×** | **Over-supplied:** half of all the videos. Average results unless it's a live confrontation or a new angle |
| "Exposed / confession" clickbait | 0.77× | Overused wording |

### 2. Title style
- **"Part N" series** (DJ Vlad style): **3.5×**. Posting a numbered series builds return viewers.
- **"Blueface on X" / "says" / "explains"** (plain and descriptive): **1.4×**
- **Quotes**: 1.2×
- **Question marks (0.64×), exclamation marks (0.86×) and emoji (0.89×) underperform.** Clickbait punctuation hurts.

### 3. Length
The 1–3 minute videos in this sample average far more views, but that bucket is still mostly music uploads, so it doesn't prove that length on its own. The research on talk clips generally says:
- shorter is easier to finish;
- **90–120s clips hold up when the hook is strong and the story is self-contained**;
- retention gets much harder past about 90s.

That's why the 2-minute clips open with a 3-second cold open and keep a headline on screen.

### 4. The biggest non-music formats
- Roast or battle shows (Wild 'N Out: 16.4M)
- Personality formats (Complex sneaker shopping: 9.6M; XXL "ABCs": 8.5M)
- Relationship interrogations (No Jumper with Sharp: 5.8M)
- Fights on stream (Kai Cenat: 2.5M)
- Getting dragged out by security (1.8M)

## How the 2-minute conversation clips are built
`--profile profiles/blueface_convo.json`
- **Length: 90–150s, aiming for 120s.** The peak moment sits about 60% of the way through, so the conversation has room to build before it.
- **Starts and ends on pauses** in the conversation, so nobody is cut off mid-sentence.
- **Scoring favours stretches that stay interesting** (15-second smoothing), not a single loud spike.
- **What it listens for:**
  - YouTube "Most Replayed" peaks (podcasts usually have these)
  - names, beef, prison, family, money and "real talk" phrases
  - sustained heated talking (an argument)
  - chat reactions on streams
- **A 3-second cold open:** the clip starts on the payoff line, then rewinds to the build-up.
- **A headline that stays on screen**, in the formats that tested best: `Blueface: "<quote>"` or "Blueface on …". Never a question.
- **The AI pass (`--ai`)** gets these findings as editing notes.

## Caveats
- This is **YouTube search data**, which favours long interviews. TikTok and Shorts performance can differ. Run the study on clip channels' `/shorts` pages to compare.
- Views are lifetime totals, not adjusted for how old a video is.
- These are correlations, not causes. Test 2–3 headline styles on your own posts.
- Clip only content you're allowed to use, and credit the source show and Blueface.

---

## Livestream clips (second study: 630 videos, 2026-12-02)
Raw tables: [`studies/blueface_streams_raw.md`](studies/blueface_streams_raw.md)

**The format that wins: Blueface as a guest, putting pressure on a big streamer.**

| Clip | Views |
|---|---|
| Blueface Forces Adin Ross to Become a Crip… | 4.4M |
| Blueface Slaps Adin Ross After He Tries to KISS Him! | 2.7M |
| Blueface & Chrisean Rock Get Into FIGHT On Stream.. | 2.5M |
| Blueface & Chrisean Rock FIGHT Kai Cenat's Dad.. | 2.3M |
| Blueface Asks Adin Ross If He Is a Crip & Makes Him Throw Up Gang Signs | 2.1M |
| BlueFace Bullies Adin Ross & Steals His Watch! | 1.5M |
| Blueface BabyMama Calls & Tells Him To Leave Adin Ross's Stream! | 889K |

- **Titles in the form "Blueface [does something to] [streamer]"** (bullies, forces, slaps, steals, pulls up): **median 286K**, about 12× the typical stream video (25K).
- **Crip and gang-sign bits:** median 1.4M (only 5 videos, so a small sample).
- **Always name the streamer.** Kai Cenat titles had a median of 85K.
- **Who posts matters.** The same moments reposted by small channels get a few thousand views (Adin-titled videos have a median of only 9K). The originals on the streamers' own channels get millions. To stand out:
  - use a better cut (the cold open, captions and a headline),
  - pick a moment the big channels didn't post,
  - or get there first.

### Length warning
In the stream sample, **1–3 minute videos did the worst** (median 4K, but only 25 videos). Shorts of 60s or less did best (1.36×), and the big hits are 8–13 minute compilations on the streamers' own channels. **Test before you commit to 2 minutes.** Post the same moment as a 45–60s cut (`--target-len 50 --cold-open 2`) and as a 2-minute cut, and keep whichever holds viewers better.

### Good source streams (full VODs to clip)
- *Kai Cenat & Blueface FULL STREAM!* (Kai Cenat Live, 1h48m, 5.6M views)
- *DDG x Blueface x Chrisean Rock FULL STREAM* (DDG Live, 2h34m)
- *Blueface PULLED UP On Kai Cenat & DID THIS..* (Adin Live, 48m)
