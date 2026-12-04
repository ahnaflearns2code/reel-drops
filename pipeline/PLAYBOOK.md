# Case Files Playbook

Standing rules for every Case Files reel. Each daily run reads this file first and follows it, and updates the Results log and rules with what the numbers show. Canonical copy: `pipeline/PLAYBOOK.md` in github.com/ahnaflearns2code/reel-drops (a copy also lives in the "IG REEL PAGE" Claude project as `claude/case-files-playbook.md`; keep both in sync when possible).

Account: Case Files (Instagram, TikTok, YouTube), posted via Buffer, org "My organization". Benchmark: Case Files #004 (McDonald's Monopoly), 56% avg watched (29.9s of 53s), 1,546 views.

## Channels (Buffer)
- Instagram (channel 6b09ce468541f09ecbc5b7d1): Reel, share to feed, AI-generated on.
- TikTok (channel 6b0f425f8541f09ecb1097af): AI-generated on, title = hook headline, short caption.
- YouTube (channel 6b0f3e0b8541f09ecb10737b; corrected 2026-12-01, the old ID here was wrong): Short, category 24 Entertainment, AI-generated on, not made for kids. Title = hook headline (under 100 chars); description = story + debate question + sources. Description line 1 = the hook, not a date/place.
- Free Buffer plan: 3 channels max (all used), 10 scheduled posts at a time.

## ElevenLabs credits
- Plan from Dec 2026: Starter (paid), ~32,700 credits/month, resets ~Jan 1 2027, as a 1-month test. Paid tier = no "Voice: elevenlabs.io" credit in captions. Budget about 700 credits per reel (narration ~650-750); exports are free. Since #006: eleven_v4 speech generation returns per-word timings in creative_get_flow_run_status (`words`), so the separate transcription step (~275 credits) is skipped. One take per reel; retake only if the read is clearly broken.
- If fewer than 1,200 credits remain, do not start a reel: notify Ahnaf instead.

- Sync rule (2026-12-03): Ahnaf edits the Project copy (`claude/case-files-playbook.md`) directly. At the start of every run, read BOTH copies and merge any rule that exists only in the Project copy into `pipeline/PLAYBOOK.md` before making the reel (on 2026-12-03 the Project copy had new hook/cover/sound rules the GitHub copy lacked, and #006 had to be rebuilt after posting was scheduled).

## Posting
- 1 reel per day, every day, same video to Instagram, TikTok and YouTube.
- One reel per day max: before making a reel, check Buffer (list_posts status scheduled/sent). If a Case Files post is already scheduled or sent for today's date (America/Toronto), do NOT make another reel today; do the analysis and playbook update only, and report that.
- Post time: 7:30 PM America/Toronto every day. The daily run starts ~5:40 PM and schedules the posts for 7:30 PM.
- ElevenLabs export links expire on the hour, roughly 2–3 hours after they're fetched. Fetch the export URL as the very last step before creating the Buffer posts.
- Check the link's `Expires=` unix time before posting: it must be at least 20 min after the 7:30 PM post time (00:30 UTC, or 23:30 UTC in summer time). A link fetched before ~6 PM Toronto can expire at 7:00 PM, before the post goes out (this happened to #004 on 2026-12-01 and was caught and refreshed). If it's too early, wait until after 6 PM Toronto and fetch again, then edit the Buffer posts' video URL.
- Timing test (after week 1): the Sunday review may propose a different post time; tell Ahnaf the recommendation rather than changing the schedule silently.

## Cover / thumbnail (every video)
- The last 0.6s of every reel is a designed cover frame (was 0.15s until #005), drawn at full size and checked before render. Order at the end is: twist → next-file tease (~1.2–1.5s) → designed cover. The cover must never be replaced by the tease card.
- #005 bug (2026-12-02): Instagram's thumbnail for #005 is the yellow "NEXT FILE: The man who bought the U.S. Navy…" card, so the grid/Explore cover advertised tomorrow's case, not today's. Before setting thumbnailOffset, confirm the frame at that exact ms is the designed cover (render that single frame and look at it). If the cover frame is shorter than ~0.15s or missing, fix the composition first.
  - Fix from #006 (2026-12-03): the offset (48.84s) did point inside #005's 0.15s cover in the source render, so the likely cause is the platform snapping to a nearby frame/keyframe of the ElevenLabs re-encode, which the workspace can't download to check. So the cover now lasts 0.6s and thumbnailOffset = video length minus 0.3s (middle of the cover). Check #006's IG grid thumbnail; if it is still the tease card, tell Ahnaf and try a 1.0s cover.
- Cover contents: "CASE FILE #NNN" folder chip; 3-line title with the dollar figure on line 1 (yellow) and the famous name/company + "SCAM" (white); the key prop; the main character; a red stamp word (RIGGED, BUSTED, FAKE); one short twist line at the bottom.
- Keep all text inside the central 3:4 area (y 240–1680 on 1080×1920) so the profile-grid crop shows it.
- Instagram and TikTok: thumbnailOffset = export length minus 0.3s, in ms (middle of the 0.6s cover; was minus 0.1s).
- YouTube Shorts: Buffer can't set a cover; YouTube picks it.

## Story rules
- One real case per reel. A lesser-known case beats an overused one (Ponzi, Madoff and Lustig are crowded). Never repeat a case already in the Results log.
- Hook in the first second: a weird fact + a famous name or company + a dollar figure on screen. No intro, no logo.
- THE FIRST 5 SECONDS DECIDE THE REEL. #005's retention fell from 100% to ~45% by 4s and ~30% by 8s (skip rate 36.4%, Instagram: "higher"), then stayed flat to the end: the ~25–30% who got past the opening watched it all. Ahnaf watched it back: people left at "it cost Wendy's millions" — the visuals there were weak and it didn't sound exciting. #005 also had no exact dollar number on screen until 5.5s. Hook rules:
  - Frame 1 shows the shocking thing itself, big and centered, already moving (the finger in the chili bowl, the tank full of water, the stolen game piece). No black frame, fade-in, title card, empty establishing shot, or slow push-in on a background.
  - Voice starts at 0.0s with no audio-tag pause or breath before the first word, and no music-only intro. Check the narration file's first word timestamp; trim leading silence to under 0.1s. (A leading [dramatically] tag cost #006 0.24s of silence; put the first tag on the second sentence instead.)
  - First spoken line = the shocking claim, under 8 words. No date, place or year in the first 5 seconds.
  - On-screen hook text at frame 1, max 6–8 words, matching the spoken line, famous name/company + shocking word highlighted. An exact dollar number on screen in the first second too.
  - Seconds 2–5: the second jolt ("it cost X millions", "but she made it up") must be the BIGGEST visual moment of the opening, never a line read over a calm or static shot. Show the damage happening: a giant red dollar counter racing up or crashing, a sales/stock chart nose-diving, an empty restaurant with chairs flipped up and a CLOSED sign swinging, customers shoving trays away, money flying out of a register. Hit it with a fast zoom/whip cut exactly on the money word, plus screen shake or a flash. New visual every ~1.5s in the first 5 seconds.
  - The narrator punches the money word (audio tag such as [emphatic] or [shocked] on that line) — it must sound like the most dramatic sentence in the reel, not a calm explanation.
  - "📁 Case File #NNN" small in a corner in the first second; it must not compete with the hook.
  - Keep the opening-level momentum through 10s, not just 5s (from #007, evidence: #006 kept ~72% at 4s but fell to ~30% by 8s during a name-intro beat). No "Name. Nickname." line over a static portrait in 5–10s: put the villain's name on screen as a label during an action shot, and make seconds 5–10 a new fact that raises the stakes (how the scheme worked, or a number), with a new visual every ~1.5s.
  - Before rendering, look at frames at 0.0s, 1.0s, 2.0s, 3.0s and 4.0s. If a stranger couldn't tell what's shocking from frame 0.0s alone, or the 2–4s frames look calmer than frame 0, redo the opening.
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
- Series identity: "📁 CASE FILE #NNN" on screen in the first second (small, corner), same cover style every day, so the profile grid looks like a show worth following.
- Next-file tease: in the final ~2s before the cover frame, show one on-screen line teasing tomorrow's case by its hook (e.g. "NEXT FILE: the man who sold the same bridge twice"). No "follow" wording; the tease is the reason to follow. Pick tomorrow's case when making today's and record it in the Next up queue below, then make that case tomorrow.
- Two-part cases about once a week for a big story: Part 1 ends on the cliffhanger, Part 2 posts the next day at the same time. Compare follows on Part 1 vs normal reels.

Comments
- End the caption with a question that has two defensible sides, tied to the twist (was the punishment fair, who's really to blame, would you have taken the deal). Not yes/no about liking the video.
- Once per reel the narrator takes one clearly-opinion stance people will push back on (e.g. "honestly, the smartest person in this story was the guy who caught him"). Opinions only, never a new factual claim about a real person.
- Guess-before-reveal: before a big number is revealed, flash "GUESS THE AMOUNT 👇" for ~1s, then reveal it. Never in the first 5 seconds.
- About once a week the caption offers two candidate cases ("Next file: the fake heiress or the $60B Ponzi?"); make the winner and say on screen "picked by you".
- Leave one deliberate unanswered detail in the caption that people will ask about.

Shares & saves
- Prefer cases tied to things viewers use (fast food, Amazon, banks, sneakers, phones, games): people send those to friends.
- When the case maps to a scam still running today, end the caption with one line "How to spot this today: ..." (save trigger).
- Put the most unbelievable number on screen big; that's what gets screenshotted and sent.

Caption format
- Line 1 = the hook. Then 2–4 short story lines. Then the two-sided question. Then "📁 Case File #NNN". Then the free-plan voice credit (only while ElevenLabs is free). Then 5–8 hashtags.
- YouTube description: same story lines + question + sources, hook first. TikTok: short version of the same.
- Mark as AI-generated everywhere.
- Instagram and TikTok turn "#004" into a hashtag link. In captions write "📁 Case File No. 004" (on-screen text keeps #NNN).

Ahnaf's part (Buffer can't do these)
- Reply to comments in the first hour after posting.
- Pin a comment with a bonus fact (Buffer's first-comment feature needs a paid Buffer plan).
- The morning after each reel, send the Instagram Insights screenshots: "How long people watched your reel" graph, skip rate, views, avg watch time, follows. Buffer doesn't give the retention curve or skip rate, and they're the best diagnostic.

## Next up queue
(Today's run fills tomorrow's case here; tomorrow's run makes it and adds the next one.)
- 2026-12-04 (#007), PROMISED ON SCREEN in #006's tease ("NEXT FILE: The bank that opened millions of accounts... nobody asked for"): Wells Fargo fake accounts. Employees under sales quotas opened millions of accounts without customers' consent (2002–2016); Feb 2020 DOJ/SEC $3B settlement; CEO John Stumpf later fined $17.5M by the OCC and banned from banking. Fact-check every figure (DOJ press release 2020-02-21, SEC 2020-38, NPR/CNBC). Bank villain + "check your own accounts" save trigger.
- Backup (#008): pick a fresh lesser-known case with a famous brand and a payback twist; fact-check before use.

## Animation standards
- Style: detailed big-head cartoon characters with detailed backgrounds.
- Something changes on screen every 2–3 seconds (every ~1.5s in the first 5 seconds): new shot, camera move, zoom, or caption beat.
- Camera motion on every shot (slow push-in, pan, or parallax). No fully static frames.
- Characters move: blinks, gestures, mouth movement during dialogue, reactions.
- Transitions: whip/zoom cuts on beat changes, not plain hard cuts throughout.
- Word-by-word captions, large, centered; key words (names, dollar figures) highlighted in color.
- Animated number counters for dollar amounts; simple animated maps for places.
- Energy curve: the first 5 seconds are the most intense part of the reel (fastest cuts, biggest motion, loudest hits); the middle can breathe; the twist gets the second-biggest moment.
- Don't draw real brand logos; use generic props and put the brand name in text only.

## Sound standards
- Narration: expressive ElevenLabs voice with direction (tension, surprise, a pause before the twist). Never flat or monotone. No pause before the first word (see hook rules).
- Opening energy (added 2026-12-03 — Ahnaf: #005's opening "didn't really sound cool"): softening the music must not make the first 5 seconds sound flat. In 0–5s use punchy, natural-sounding hits: a deep impact on the hook word, a cash-register ka-ching or coins pouring on the money line, a quick record-scratch or tape-stop before the second jolt. These hits can be louder than the music bed (still under the voice). The soft noir-jazz bed starts under the story after ~5s or sits very low until then (from #006: music clip fade_in 5.0 in the composition).
- Background music (updated 2026-12-02 — Ahnaf: the music sounded synthetic/AI, too sharp and robotic):
  - No code-generated or synthesized music: no oscillator tones (sine/square/saw), no chiptune, no bright synth leads, arps or buzzy basslines.
  - Music must sound like real instruments: soft piano, muted/pizzicato strings, upright bass, brushed drums, warm low pads, noir-jazz or lo-fi feel. If generating it (e.g. ElevenLabs music), prompt for "warm, acoustic, real instruments, soft, mellow, no synths, no electronic leads" and avoid "epic", "EDM", "cinematic hits". Check the credit cost first and stay inside the per-reel budget.
  - Soften the music bed before mixing: low-pass around 6–8 kHz, cut 2–5 kHz by ~3–4 dB, add light room reverb. No hard-clipped or limiter-pumped music.
  - Keep it quiet: music about 18–22 dB under the voice while narration plays, rising only in gaps. No music stinger louder than the voice.
  - Reusable track (from #005): ElevenLabs Music v2.5, 45.0s acoustic noir-jazz (felt piano, pizzicato strings, upright bass, brushes, fade-out in the last 3s), made in flow n0i3hpHDva5yp4H8inzS (music node d37QJTR9vDjZlf0RFrqt, generation Mdz6HzHgOnSB8G7H44wj), softened by an Audio Effects node (small_room, distance 0.35, free; node nm1HNBnNUDY0if4l7U2K, generation enNq96PXZY7Y9VDaTrRx, 45.67s). Reuse it in each new flow (creative_add_flow_asset_node with the softened generation id) instead of paying ~700 credits for new music every day.
  - The composition has no trim: its length = the longest track. So the music must never be longer than the video. The softened track is 45.67s, so build each reel to at least 45.7s (Test 1 reels: exactly 45.7s, padding the tease/cover; a 45.0s video would leave 0.67s of music after the cover frame and break thumbnailOffset). A 55s track made on 2026-12-02 (generation zbQosmSvoTh0cydtz7xk) stretched the #005 export to 55.7s and was dropped; don't use it.
  - Mixing: the workspace can't download ElevenLabs audio, so the music can't be EQ'd or ducked in code. Put it as a third composition track (fade_in 0.5, fade_out 1.5) at volume ~0.12 (about −18 dB) under voice 1.0 and the SFX bed 0.85.
- Sound effects: prefer natural, recorded-sounding effects (paper, footsteps, typewriter, gavel, cash register, crowd murmur, room tone) over synthetic whooshes/risers/booms. Keep risers and hits soft and short, a few per reel, not on every cut. From #005 the code SFX bed is low-passed at 7.5 kHz, peaks ~−9 dBFS, booms/risers/buzzers/sirens cut to ~35–40% and low-passed, whooshes only on the 4 biggest beat changes (see ep05/sound.py). Exception from #006: the hits in 0–5s and on the twist go back to full strength (natural-sounding, not synthetic; see ep06/sound.py).
- No dead silence. Mix clean: voice always clearly on top.
- Listen check before posting: play the first 10 seconds of the final mix. If the music sounds bright, buzzy, metallic or "robotic", lower it, soften it further, or swap the track. If the opening sounds calm or flat, add hits. (Scheduled runs can't download the ElevenLabs export to listen; until that's possible, keep music at ~0.12 and ask Ahnaf to flag any reel that sounds off.)

## Metrics to analyze per reel (from Buffer, 24–48h after posting)
- Views, reach, views ÷ reach (replays)
- Avg watch time and % of reel watched
- Skip rate and the shape of the retention curve, from Ahnaf's Insights screenshots: a drop in 0–3s = hook/first frame; a drop in the middle = pacing or audio; a drop near the end = payoff.
- Total watch time
- Likes, comments, shares, saves, engagement rate
- Shares and saves per 1,000 reach
- Compare against #004 and against the running average, per platform. Note what was different about the reel and whether it helped.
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
  - Note 2026-12-03: #005's loss happened in the first 4–8 seconds, which length can't explain (a shorter reel doesn't change the opening). Don't count #005 against shorter length; judge Test 1 on #006/#007 plus the curve after the 8s mark.
- Note 2026-12-02: the softer, real-instrument music change (Sound standards) is a quality fix requested by Ahnaf, not a test; it applies from #005 alongside Test 1.
- Note 2026-12-03: the stricter hook rules, opening-energy sound rules and the cover-frame check are fixes for clear failures in #005, not tests; they apply from #006.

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
  - update 2026-12-03 7 AM (Ahnaf's IG Insights screenshots, ~12h old): 136 views · 106 viewers · avg 14s of 48s = 29% (vs #004's 56%) · skip rate 36.4% ("higher" than typical) · 0 likes/saves/reposts/comments/shares/follows · views tracking below "your typical reel" line (136 vs ~165 at the same age). Retention curve: 100% → ~45% by ~4s → ~30% by ~8s → flat ~25% to the end. IG thumbnail = the NEXT FILE tease card, not the designed cover (cover bug).
  - Ahnaf's review (watched it back, 2026-12-03): the drop lines up with the "it cost Wendy's millions" beat — the visuals there were weak and it didn't sound exciting. Verdict: the hook line got the first second, but the second beat was a calm line over a weak shot, and the softened SFX/music made the opening flat. Fixes from #006: second-jolt visual rules, opening-energy sound rules, cover check.
  - update 2026-12-03 run (IG ~18h old, Buffer metrics 13:45 Toronto): 138 views · reach 109 · views/reach 1.27 · avg 15.0s of 48.9s = 31% · 0 likes · 0 comments · 0 shares · 0 saves · 28 min watched. vs #004 at the same age: views −91%, % watched −25 pts (56→31), avg watch time halved (29.8s→15.0s). Worst Case Files reel since #002. IG barely distributed it (reach 109 vs 996), which follows from viewers leaving in the first ~15s. What was different: (1) the hook had NO dollar figure on screen in the first second (first $ at 5.5s, "$ MILLIONS" without a number) and opened on a gross-out image (finger in chili) — this breaks the standing hook rule; (2) new acoustic music bed; (3) 48.9s length (Test 1 reel 1); (4) engagement features (GUESS flash, opinion line, tease). Verdict: matches Ahnaf's read (opening lost them); #006 applies the new hook rules: "HE BOUGHT THE U.S. NAVY" + a $35,000,000 price tag on a warship from frame 1, steak-slam + cash-rain second jolt at 2.8–5s, full-strength opening hits. Test 1 reel 1 is confounded by the hook; judge Test 1 on #006/#007.
  - TikTok: 4 views · avg 4.2s = 9% · 0 likes. YouTube: Buffer metrics stale (refreshed 3 min after posting); unknown.
- 2026-12-03 · #006 Fat Leonard (Leonard Francis / Glenn Defense Marine Asia) · scheduled 7:30 PM on IG + TikTok + YouTube Short (Buffer posts 6b11f4c714223b8cae3ecfbf, 6b11f4c914223b8cae3ed06d, 6b11f4cbb11eec9df10745c1; video swapped at 6:06 PM to v2 (opening rebuilt after merging Ahnaf's project-copy hook rules), export link expires 9:00 PM; ElevenLabs flow C5xPngA3WzH4b8RUrny9, composition node 7OWZiGfB90vSNkqaZwgE; 652 credits used) · hook "This man bought the U.S. Navy... with steak dinners" (first word at 0.24s, slightly over the 0.1s rule) with "HE BOUGHT THE U.S. NAVY" + $35,000,000 price tag on a warship from frame 1, SOLD stamp at 1.4s, giant steak slam + cash rain at 2.8–5s, small corner badge, full-strength opening SFX, music fade-in 5s, 0.6s cover with thumbnailOffset = length − 0.3s · 45.7s (Test 1 reel 2; 90 words → 43.8s VO) · same acoustic music at 0.12 + soft SFX bed, GUESS THE TOTAL flash before $35M, opinion line ("Fifteen years. Honestly? A bargain."), prisoner-swap twist in last 5s, next-file tease (Wells Fargo), unanswered caption detail (who the U.S. gave up in the swap) · stats pending (judge in 2026-12-04/05 runs)
  - early 2026-12-03 8:16 PM (Ahnaf's IG Insights, ~45 min old): 144 views · 43 viewers · avg 14s of 45.7s = 31% · 2 likes · 0 comments/shares/saves/follows · views running far ahead of "your typical reel" line at the same age (~144 vs ~30). Thumbnail = the designed cover (0.6s cover fix worked). Retention: 100% → ~72% at 4s (#005: ~45%) → ~50% at ~6s → ~30% at ~8s → flat ~22–25% to the end. Read: the new opening held people through the steak slam (0–5s), but the leak moved to 5–8s, which is the "Leonard Francis. Fat Leonard." name-card beat (static portrait on a dark background, no new information). Whoever gets past 8s watches to the end, so the middle and ending are fine. Avg watch time is flat vs #005 (14s/31% vs 15s/31%) and well below #004 (29.8s/56%). Everything that changed at #005 is a suspect, not just the opening: shorter length (Test 1), the quiet acoustic music in place of #004's louder bed, softened SFX, GUESS flash, next-file tease. If #007 (with the 5–10s fix) is still ~30%, the next run should propose to Ahnaf reverting to #004's format (~50–53s, louder music/SFX) one variable at a time, starting with length.

## Running averages (Instagram, Case Files reels)
- After #003 (3 reels): views 463 · % watched 40% (36/36/50) · shares+saves per 1k reach 0. TikTok and YouTube start with #004.
- After #004 (4 reels, latest Buffer numbers 2026-12-02): views 759 (178/137/1,175/1,546) · % watched 44% (36/35/49/56) · likes per 1k reach 10.8 (#003 11.5, #004 20.1) · shares+saves per 1k reach 0 · comments per 1k reach 0.3. TikTok (#004 only): 10 views, 34%. YouTube: no reliable data yet.
- After #005 (5 reels, Buffer numbers 2026-12-03): views 635 (178/137/1,175/1,549/138) · % watched 41% (36/34/49/56/31) · likes per 1k reach: #003 11.5, #004 20.1, #005 0 · shares+saves per 1k reach 0 on every reel · comments per 1k reach ~0.2. TikTok (#004/#005): 14 and 4 views, 29% and 9% watched. YouTube: no reliable data (Buffer refreshes YouTube metrics only right after posting).
- Safety-stop watch: #005 is below average on both % watched and views. If #006 and #007 are also both below, the 2026-12-05 run must pause and message Ahnaf instead of posting.
