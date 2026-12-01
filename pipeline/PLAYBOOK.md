# Case Files Playbook

Standing rules for every Case Files reel. Each daily run reads this file first and follows it, and updates the Results log and rules with what the numbers show. Canonical copy: `pipeline/PLAYBOOK.md` in github.com/ahnaflearns2code/reel-drops (a copy also lives in the "IG REEL PAGE" Claude project as `claude/case-files-playbook.md`; keep both in sync when possible).

Account: Case Files (Instagram, TikTok, YouTube), posted via Buffer, org "My organization". Benchmark: Case Files #003 (Salad Oil → Buffett), 51% avg watched, 999 views.

## Channels (Buffer)
- Instagram (channel 6b09ce468541f09ecbc5b7d1): Reel, share to feed, AI-generated on.
- TikTok (channel 6b0f425f8541f09ecb1097af): AI-generated on, title = hook headline, short caption.
- YouTube (channel 6b0f3e0b8541f09ecb10737b; corrected 2026-12-01, the old ID here was wrong): Short, category 24 Entertainment, AI-generated on, not made for kids. Title = hook headline (under 100 chars); description = story + debate question + sources.
- Free Buffer plan: 3 channels max (all used), 10 scheduled posts at a time.

## ElevenLabs credits
- Plan from Dec 2026: Starter (paid), ~32,700 credits/month, resets ~Jan 1 2027, as a 1-month test. Paid tier = no "Voice: elevenlabs.io" credit in captions. Budget about 1,000 credits per reel (narration ~750 + transcription ~275); exports are free. One take per reel; retake only if the read is clearly broken.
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
- "📁 Case File #NNN" on screen in the first second.
- Last ~2s before the cover frame: the next-file tease line (see Engagement & growth strategy).
- Full arc: scheme → how it fooled everyone → collapse/arrest → sentence → twist.
- Prefer cases with a villain people hate (bank, landlord, scammer who hit ordinary people), and a payback or outrage twist when the facts support it.
- Open loop at the midpoint ("but that's not the crazy part…").
- End on the twist in the last 5 seconds, then loop back to the start visually.
- Target length 40–45s (script ~100 words).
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
- 2026-12-02 (#005), suggested, not yet fact-checked: Wendy's chili finger (2005). Woman claimed a finger in her Wendy's chili; Wendy's lost millions in sales; the finger came from her husband's coworker's workplace accident; both went to prison. Fast-food tie = share trigger. No on-screen tease promised, so the run may swap it if facts don't hold up.
- Backup: "Fat Leonard" (Leonard Francis) US Navy bribery, escaped house arrest, sent home in a 2023 prisoner swap.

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
- Layered sound effects on nearly every beat: whooshes on cuts, risers before reveals, hits/booms on twists, themed effects (cash register, typewriter, gavel, sirens), room tone per scene.
- Music matches the story beat (tension → reveal → payoff) and ducks under the voice.
- No dead silence. Mix loud and clean: voice always clearly on top.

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
- Test 1 (from 2026-12-02): reel length. Baseline: #003/#004 (~53–62s). Test: 40–45s (~100-word script). Decide after 3 reels.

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
- 2026-12-01 · #004 McDonald's Monopoly (Jacobson) · scheduled 7:30 PM on IG + TikTok + YouTube Short (Buffer posts 6b0f3aca07551f3ded5393eb, 6b0f42c25cc14d2c869d35f1, 6b0f41ca4d8d8b8a733a8ea6) · 53s (longer than target), first designed cover, debate-question caption, no next-file tease · stats pending (judge 2026-12-03 run). Video link refreshed at ~6 PM run because the original expired 7:00 PM; caption credit dropped (paid tier).

## Running averages (Instagram, Case Files reels)
- After #003 (3 reels): views 463 · % watched 40% (36/36/50) · shares+saves per 1k reach 0. TikTok and YouTube start with #004.
