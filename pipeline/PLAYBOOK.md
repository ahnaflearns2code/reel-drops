# Case Files Playbook

Standing rules for every Case Files reel. Each daily run reads this file first and follows it, and updates the Results log and rules with what the numbers show. Canonical copy: `pipeline/PLAYBOOK.md` in github.com/ahnaflearns2code/reel-drops (a copy also lives in the "IG REEL PAGE" Claude project as `claude/case-files-playbook.md`; keep both in sync when possible).

Account: Case Files (Instagram, TikTok, YouTube), posted via Buffer, org "My organization". Benchmark: Case Files #003 (Salad Oil → Buffett), 51% avg watched, 999 views.

## Channels (Buffer)
- Instagram (channel 6b09ce468541f09ecbc5b7d1): Reel, share to feed, AI-generated on.
- TikTok (channel 6b0f425f8541f09ecb1097af): AI-generated on, title = hook headline, short caption.
- YouTube (channel 6b0f3e0b8541f09ecb10737b; corrected 2026-12-01, the old ID here was wrong): Short, category 24 Entertainment, AI-generated on, not made for kids. Title = hook headline (under 100 chars); description = story + debate question + sources.
- Free Buffer plan: 3 channels max (all used), 10 scheduled posts at a time.

## ElevenLabs credits
- Plan from Dec 2026: Starter (paid), ~32,700 credits/month, resets ~Jan 1 2027, as a 1-month test. Paid tier = no "Voice: elevenlabs.io" credit in captions. Budget about 700 credits per reel (narration ~650-750); exports are free. Since #006: eleven_v4 speech generation returns per-word timings in creative_get_flow_run_status (`words`), so the separate transcription step (~275 credits) is skipped. One take per reel; retake only if the read is clearly broken.
- If fewer than 1,200 credits remain, do not start a reel: notify Ahnaf instead.

## Posting
- 1 reel per day, every day, same video to Instagram, TikTok and YouTube.
- One reel per day max: before making a reel, check Buffer (list_posts status scheduled/sent). If a Case Files post is already scheduled or sent for today's date (America/Toronto), do NOT make another reel today; do the analysis and playbook update only, and report that.
- Post time: 7:30 PM America/Toronto every day. The daily run starts ~5:40 PM and schedules the posts for 7:30 PM.
- ElevenLabs export links expire on the hour, roughly 2–3 hours after they're fetched. Fetch the export URL as the very last step before creating the Buffer posts.
- Check the link's `Expires=` unix time before posting: it must be at least 20 min after the 7:30 PM post time (00:30 UTC, or 23:30 UTC in summer time). A link fetched before ~6 PM Toronto can expire at 7:00 PM, before the post goes out (this happened to #004 on 2026-12-01 and was caught and refreshed). If it's too early, wait until after 6 PM Toronto and fetch again, then edit the Buffer posts' video URL.
- Timing test (after week 1): the Sunday review may propose a different post time; tell Ahnaf the recommendation rather than changing the schedule silently.

## Cover / thumbnail (every video)
- The last 0.15s of every reel is a designed cover frame, drawn at full size and checked before render.
- Cover contents: "CASE FILE #NNN" folder chip; 3-line title with the dollar figure on line 1 (yellow) and the famous name/company + "SCAM" (white); the key prop; the main character; a red stamp word (RIGGED, BUSTED, FAKE); one short twist line at the bottom.
- Keep all text inside the central 3:4 area (y 240–1680 on 1080×1920) so the profile-grid crop shows it.
- Instagram and TikTok: thumbnailOffset = video length minus 0.1s, in ms.
- YouTube Shorts: Buffer can't set a cover; YouTube picks it.

## Story rules
- One real case per reel. A lesser-known case beats an overused one (Ponzi, Madoff and Lustig are crowded). Never repeat a case already in the Results log.
- Hook in the first second: a weird fact + a famous name or company + a dollar figure on screen. No intro, no logo.
  - Check the still at t=0.5s before rendering: it must show an exact dollar number AND the famous name/company. #005 missed this (no number until 5.5s) and had the worst retention so far (31%).
- "📁 Case File #NNN" on screen in the first second.
- Last ~2s before the cover frame: the next-file tease line (see Engagement & growth strategy).
- Full arc: scheme → how it fooled everyone → collapse/arrest → sentence → twist.
- Prefer cases with a villain people hate (bank, landlord, scammer who hit ordinary people), and a payback or outrage twist when the facts support it.
- Open loop at the midpoint ("but that's not the crazy part…").
- End on the twist in the last 5 seconds, then loop back to the start visually.
- Target length 40–45s. Brian on eleven_v4 with audio tags reads ~2.25 words/s plus pauses: 106 words came out at 47.2s (#005). Write 85–90 words to land 40–45s including the 1.5s tease + cover.
- Fact-check against 2+ reliable sources. Real names: stick to the public record; say "allegedly" for anything unproven. No cases involving minors, sexual crimes, or living private individuals who were never charged.

## Engagement & growth strategy (followers first, then shares, comments, likes)
Never use generic CTAs: no "like and subscribe", "follow for more", "smash that", "comment YES", "subscribe for a new case every day". Every engagement driver must come from the story itself.

Followers
- Series identity: "📁 CASE FILE #NNN" on screen in the first second, same cover style every day, so the profile grid looks like a show worth following.
- Next-file tease: in the final ~2s before the cover frame, show one on-screen line teasing tomorrow's case by its hook (e.g. "NEXT FILE: the man who sold the same bridge twice"). No "follow" wording; the tease is the reason to follow. Pick tomorrow's case when making today's and record it in the Next up queue below, then make that case tomorrow.
- Two-part cases about once a week for a big story: Part 1 ends on the cliffhanger, Part 2 posts the next day at the same time. Compare follows on Part 1 vs normal reels.

Comments
- End the caption with a question that has two defensible sides, tied to the twist (was the punishment fair, who's really to blame, would you have taken the deal). Not yes/no about liking the video.
- Once per reel the narrator takes one clearly-opinion stance people will push back on (e.g. "honestly, the smartest person in this story was the guy who caught him"). Opinions only, never a new factual claim about a real person.
- Guess-before-reveal: before a big number is revealed, flash "GUESS THE AMOUNT 👇" for ~1s, then reveal it.
- About once a week the caption offers two candidate cases ("Next file: the fake heiress or the $60B Ponzi?"); make the winner and say on screen "picked by you".
- Leave one deliberate unanswered detail in the caption that people will ask about.

Shares & saves
- Prefer cases tied to things viewers use (fast food, Amazon, banks, sneakers, phones, games): people send those to friends.
- When the case maps to a scam still running today, end the caption with one line "How to spot this today: ..." (save trigger).
- Put the most unbelievable number on screen big; that's what gets screenshotted and sent.

Caption format
- Line 1 = the hook. Then 2–4 short story lines. Then the two-sided question. Then "📁 Case File #NNN". Then the free-plan voice credit (only while ElevenLabs is free). Then 5–8 hashtags.
- YouTube description: same story lines + question + sources. TikTok: short version of the same.
- Mark as AI-generated everywhere.
- Instagram and TikTok turn "#004" into a hashtag link. In captions write "📁 Case File No. 004" (on-screen text keeps #NNN).

Ahnaf's part (Buffer can't do these)
- Reply to comments in the first hour after posting.
- Pin a comment with a bonus fact (Buffer's first-comment feature needs a paid Buffer plan).

## Next up queue
(Today's run fills tomorrow's case here; tomorrow's run makes it and adds the next one.)
- 2026-12-04 (#007), PROMISED ON SCREEN in #006's tease ("NEXT FILE: The bank that opened millions of accounts... nobody asked for"): Wells Fargo fake accounts. Employees under sales quotas opened millions of accounts without customers' consent (2002–2016); Feb 2020 DOJ/SEC $3B settlement; CEO John Stumpf later fined $17.5M by the OCC and banned from banking. Fact-check every figure (DOJ press release 2020-02-21, SEC 2020-38, NPR/CNBC). Bank villain + "check your own accounts" save trigger.
- Backup (#008): pick a fresh lesser-known case with a famous brand and a payback twist; fact-check before use.

## Animation standards
- Style: detailed big-head cartoon characters with detailed backgrounds.
- Something changes on screen every 2–3 seconds: new shot, camera move, zoom, or caption beat.
- Camera motion on every shot (slow push-in, pan, or parallax). No fully static frames.
- Characters move: blinks, gestures, mouth movement during dialogue, reactions.
- Transitions: whip/zoom cuts on beat changes, not plain hard cuts throughout.
- Word-by-word captions, large, centered; key words (names, dollar figures) highlighted in color.
- Animated number counters for dollar amounts; simple animated maps for places.
- Don't draw real brand logos; use generic props and put the brand name in text only.

## Sound standards
- Narration: expressive ElevenLabs voice with direction (tension, surprise, a pause before the twist). Never flat or monotone.
- Background music (updated 2026-12-02 — Ahnaf: the music sounded synthetic/AI, too sharp and robotic):
  - No code-generated or synthesized music: no oscillator tones (sine/square/saw), no chiptune, no bright synth leads, arps or buzzy basslines.
  - Music must sound like real instruments: soft piano, muted/pizzicato strings, upright bass, brushed drums, warm low pads, noir-jazz or lo-fi feel. If generating it (e.g. ElevenLabs music), prompt for "warm, acoustic, real instruments, soft, mellow, no synths, no electronic leads" and avoid "epic", "EDM", "cinematic hits". Check the credit cost first and stay inside the per-reel budget.
  - Soften the music bed before mixing: low-pass around 6–8 kHz, cut 2–5 kHz by ~3–4 dB, add light room reverb. No hard-clipped or limiter-pumped music.
  - Keep it quiet: music about 18–22 dB under the voice while narration plays, rising only in gaps. No music stinger louder than the voice.
  - Reusable track (from #005): ElevenLabs Music v2.5, 45.0s acoustic noir-jazz (felt piano, pizzicato strings, upright bass, brushes, fade-out in the last 3s), made in flow n0i3hpHDva5yp4H8inzS (music node d37QJTR9vDjZlf0RFrqt, generation Mdz6HzHgOnSB8G7H44wj), softened by an Audio Effects node (small_room, distance 0.35, free; node nm1HNBnNUDY0if4l7U2K, generation enNq96PXZY7Y9VDaTrRx, 45.67s). Reuse it in each new flow (creative_add_flow_asset_node with the softened generation id) instead of paying ~700 credits for new music every day.
  - The composition has no trim: its length = the longest track. So the music must never be longer than the video. The softened track is 45.67s, so build each reel to at least 45.7s (Test 1 reels: exactly 45.7s, padding the tease/cover; a 45.0s video would leave 0.67s of music after the cover frame and break thumbnailOffset). A 55s track made on 2026-12-02 (generation zbQosmSvoTh0cydtz7xk) stretched the #005 export to 55.7s and was dropped; don't use it.
  - Mixing: the workspace can't download ElevenLabs audio, so the music can't be EQ'd or ducked in code. Put it as a third composition track (fade_in 0.5, fade_out 1.5) at volume ~0.12 (about −18 dB) under voice 1.0 and the SFX bed 0.85.
- Sound effects: prefer natural, recorded-sounding effects (paper, footsteps, typewriter, gavel, cash register, crowd murmur, room tone) over synthetic whooshes/risers/booms. Keep risers and hits soft and short, a few per reel, not on every cut. From #005 the code SFX bed is low-passed at 7.5 kHz, peaks ~−9 dBFS, booms/risers/buzzers/sirens cut to ~35–40% and low-passed, whooshes only on the 4 biggest beat changes (see ep05/sound.py).
- No dead silence. Mix clean: voice always clearly on top.
- Listen check before posting: play the first 10 seconds of the final mix. If the music sounds bright, buzzy, metallic or "robotic", lower it, soften it further, or swap the track. (Scheduled runs can't download the ElevenLabs export to listen; until that's possible, keep music at ~0.12 and ask Ahnaf to flag any reel that sounds off.)

## Metrics to analyze per reel (from Buffer, 24–48h after posting)
- Views, reach, views ÷ reach (replays)
- Avg watch time and % of reel watched
- Total watch time
- Likes, comments, shares, saves, engagement rate
- Shares and saves per 1,000 reach
- Compare against #003 and against the running average, per platform. Note what was different about the reel and whether it helped.
- Comments per 1,000 reach.
- Follows per reel come from Instagram Insights (Ahnaf sends screenshots); treat follows as the top-priority metric when he provides them.

## Testing (one change at a time)
- Test exactly ONE variable at a time. Everything else stays the same as the current best version.
- Keep each test for 3 reels in a row before judging it: one reel's numbers are mostly luck (the case itself changes every day).
- Judge it against the running average of the 3 reels before the test, on % watched first, then 3-second skip rate, then shares+saves per 1,000 reach. Keep the change only if it wins clearly; otherwise revert.
- Testable variables, in priority order: (1) hook style of the first 2 seconds, (2) reel length, (3) caption question style, (4) next-file tease wording, (5) cover design, (6) music/SFX intensity. Story choice is not a test variable.
- Log every test in the Experiment log below: start date, variable, version A vs B, the 3 reels, result, decision.

## Experiment log
- Test 1 (from 2026-12-02): reel length. Baseline: #003/#004 (~53–62s; IG 49%/56% watched). Test: 40–45s. Reel 1 of 3 = #005 at 48.9s (overshot: 106-word script read at 47.2s). Reels 2–3 (#006, #007): 85–90 words, final video exactly 45.7s (the reusable music track is 45.67s). Decide after 3 reels.
  - #006 (2026-12-03): 90 words read at 43.76s; video 45.7s. On target.
  - Note: #005 also adds the next-file tease, GUESS THE AMOUNT flash and narrator opinion line for the first time. These are standing engagement rules, not test variables, but they overlap Test 1, so judge Test 1 on % watched only and read shares/saves/comments separately.
- Note 2026-12-02: the softer, real-instrument music change (Sound standards) is a quality fix requested by Ahnaf, not a test; it applies from #005 alongside Test 1.

## Sunday deep review
- Rank the week's reels per platform by % watched, shares and saves per 1,000 reach.
- Update the rules above with what won and what lost (cite the numbers).
- Send Ahnaf a short summary: best reel, worst reel, what changes next week.

## Safety stop
- If 3 reels in a row land below the running average, pause (skip making a new reel) and message Ahnaf instead of posting.

## Results log
(Each run adds one line: date · case · views · % watched · shares · saves · what was different · verdict)
- 2026-11-27 · #001 Eiffel Tower (Lustig) · 178 views · ~36% · 0 shares · 0 saves · first episode · baseline
- 2026-11-27 · #002 Poyais (MacGregor) · 137 views · 36% · 0 · 0 · posted 7:10 PM · below baseline
- 2026-12-01 · #003 Salad Oil → Buffett · 999 views · 51% · 0 · 0 · weird-fact + famous-name hook, posted ~12:10 AM · best so far
  - update 2026-12-01 run (IG only, ~18h old): 1,075 views · reach 802 · views/reach 1.34 · avg 31s of 62s = 50% · 7 likes · 0 comments/shares/saves · 408 min watched. Still ~7x the views of #001/#002 and +14 pts on % watched. Weak spot: zero shares/saves/comments; the engagement strategy (two-sided question, next-file tease) starts with #004/#005.
- 2026-12-01 · #004 McDonald's Monopoly (Jacobson) · posted 7:30 PM on IG + TikTok + YouTube Short (Buffer posts 6b0f3aca07551f3ded5393eb, 6b0f42c25cc14d2c869d35f1, 6b0f41ca4d8d8b8a733a8ea6) · 53s (longer than target), first designed cover, debate-question caption, no next-file tease · stats pending (judge 2026-12-03 run). Video link refreshed at ~6 PM run because the original expired 7:00 PM; caption credit dropped (paid tier).
  - update 2026-12-02 run (IG ~18h old at metrics refresh): 1,546 views · reach 995 · views/reach 1.55 · avg 29.9s of 53s = 56% · 20 likes · 0 comments · 0 shares · 0 saves · 525 min watched. vs #003 (same age-ish): views +32%, % watched +7 pts (49→56), likes 2x, replays up (1.34→1.55). Different: 53s vs 62s, designed cover frame, 7:30 PM post time vs ~12:10 AM, debate-question caption. Verdict: best so far on IG; shorter + prime-time posting likely helped watch %. Debate question did NOT produce comments (0); engagement levers still not firing.
  - TikTok: 10 views · avg 18.2s of 53s = 34% · 0 likes (new account, no distribution yet). YouTube: 0 views reported, but Buffer last refreshed YouTube metrics 2 min after posting, so treat as unknown.
- 2026-12-02 · #005 Wendy's chili finger (Anna Ayala, 2005) · scheduled 7:30 PM on IG + TikTok + YouTube Short (Buffer posts 6b10a34b37ad1221ca0ccdb0, 6b10a34d31d76fbe66a7e065, 6b10a34f31d76fbe66a7e167; export link expires 9:00 PM) · hook "She found a finger in her Wendy's chili" · 48.9s (Test 1 reel 1, overshot 45s target) · first reel with acoustic ElevenLabs music (45s noir-jazz at 0.12, fades before the twist) + softened SFX bed, next-file tease (Fat Leonard), GUESS THE AMOUNT flash before $21M, narrator opinion ("Nine years feels cheap"), twist in last 5s ($50 debt), fast-food share trigger, "catch" detail left in caption · stats pending (judge in 2026-12-04 run)
  - update 2026-12-03 run (IG ~18h old, Buffer metrics 13:45 Toronto): 138 views · reach 109 · views/reach 1.27 · avg 15.0s of 48.9s = 31% · 0 likes · 0 comments · 0 shares · 0 saves · 28 min watched. vs #004 at the same age: views −91%, % watched −25 pts (56→31), avg watch time halved (29.8s→15.0s). Worst Case Files reel since #002. IG barely distributed it (reach 109 vs 996), which follows from viewers leaving in the first ~15s. What was different: (1) the hook had NO dollar figure on screen in the first second (first $ at 5.5s, "$ MILLIONS" without a number) and opened on a gross-out image (finger in chili) — this breaks the standing hook rule; (2) new acoustic music bed; (3) 48.9s length (Test 1 reel 1); (4) engagement features (GUESS flash, opinion line, tease). Verdict: one reel is mostly luck, but the hook-rule miss is the most likely cause; #006 restores "$35,000,000 + U.S. NAVY" on screen from frame 1. Test 1 reel 1 is confounded by the hook; judge Test 1 on #006/#007.
  - TikTok: 4 views · avg 4.2s = 9% · 0 likes. YouTube: Buffer metrics stale (refreshed 3 min after posting); unknown.
- 2026-12-03 · #006 Fat Leonard (Leonard Francis / Glenn Defense Marine Asia) · scheduled 7:30 PM on IG + TikTok + YouTube Short (Buffer posts 6b11f4c714223b8cae3ecfbf, 6b11f4c914223b8cae3ed06d, 6b11f4cbb11eec9df10745c1; export fetched 6:01 PM, link expires 9:00 PM; ElevenLabs flow C5xPngA3WzH4b8RUrny9) · hook "This man bought the U.S. Navy... with steak dinners" with "$35,000,000 FROM THE U.S. NAVY" on screen from frame 1 · 45.7s (Test 1 reel 2; 90 words → 43.8s VO) · same acoustic music at 0.12 + soft SFX bed, GUESS THE TOTAL flash before $35M, opinion line ("Fifteen years. Honestly? A bargain."), prisoner-swap twist in last 5s, next-file tease (Wells Fargo), unanswered caption detail (who the U.S. gave up in the swap) · stats pending (judge in 2026-12-04/05 runs)

## Running averages (Instagram, Case Files reels)
- After #003 (3 reels): views 463 · % watched 40% (36/36/50) · shares+saves per 1k reach 0. TikTok and YouTube start with #004.
- After #004 (4 reels, latest Buffer numbers 2026-12-02): views 759 (178/137/1,175/1,546) · % watched 44% (36/35/49/56) · likes per 1k reach 10.8 (#003 11.5, #004 20.1) · shares+saves per 1k reach 0 · comments per 1k reach 0.3. TikTok (#004 only): 10 views, 34%. YouTube: no reliable data yet.
- After #005 (5 reels, Buffer numbers 2026-12-03): views 635 (178/137/1,175/1,549/138) · % watched 41% (36/34/49/56/31) · likes per 1k reach: #003 11.5, #004 20.1, #005 0 · shares+saves per 1k reach 0 on every reel · comments per 1k reach ~0.2. TikTok (#004/#005): 14 and 4 views, 29% and 9% watched. YouTube: no reliable data (Buffer refreshes YouTube metrics only right after posting).
- Safety-stop watch: #005 is below average on both % watched and views. If #006 and #007 are also both below, the 2026-12-05 run must pause and message Ahnaf instead of posting.
