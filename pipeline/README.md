# Case Files reel pipeline

How each daily Case Files reel is made (worked example: `ep04/`, McDonald's Monopoly).

1. **Pick + fact-check a case** (2+ reliable sources). Follow `PLAYBOOK.md`.
2. **Narration** in ElevenLabs: create a flow, `creative_generate_speech` with model `eleven_v4`,
   voice `nPczCjzI2devNBz1zQrb` (Brian), `generations_count: 1`, audio tags like `[dramatically]`.
   Estimate first (`estimate_only`), then run the node that the estimate created.
3. **Word timings**: the eleven_v4 speech result in `creative_get_flow_run_status` already includes `words` with start/end (since #006); save those (drop `[tag]` words) and skip transcription. Fallback only if missing: `creative_transcribe_audio` (`eleven_scribe_v1`, connect_from the TTS node), then
   `creative_get_flow_run_status` returns `words` with start/end. Save as `words.json` (drop `[tag]` words).
   The workspace cannot download from elevenlabsusercontent.com, so the voice never comes into the workspace.
4. **Animate** with pycairo (`pip install --break-system-packages pycairo`): copy `ep04/episode.py`,
   rewrite the `@shot` functions for the new story, keep camera/captions/badge/cover code.
   Draw stills (`python3 episode.py stills 1.0 10.0 ...`) and look at them before rendering.
   Render in two halves in parallel: `python3 episode.py part 0 N/2 p1.mp4` and `part N/2 N p2.mp4`, concat with `-c copy`.
5. **Sound bed** (SFX + music, ducked under the voice timings): adapt `ep04/sound.py` -> `bed.wav`.
   Mux: `ffmpeg -i video.mp4 -i bed.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest work/case-files-epNN-SLUG-bed.mp4`.
6. **Host** the video+bed: commit to `work/` and push; raw URL =
   `https://raw.githubusercontent.com/ahnaflearns2code/reel-drops/main/work/<file>`.
7. **Mix with voice in ElevenLabs**: `creative_attach_reference_file` (url, flow_id) -> video node;
   add a `composition` node (`eleven_composition`) with two tracks: video node (volume 0.85) and the TTS node
   (volume 1.0), `auto_mix: true`. Run it (free). The result's `content.mp4` signed URL is the final reel.
   Signed URLs expire on the hour about 2–3 hours after you fetch them; fetch it right before posting.
8. **Post via Buffer** to Instagram (reel, shareToFeed, isAiGenerated), TikTok (isAiGenerated, title) and
   YouTube (short, categoryId 24, isAiGenerated, madeForKids false). Instagram/TikTok `thumbnailOffset` =
   export length - 300 ms (middle of the 0.6s cover frame; see PLAYBOOK.md).
