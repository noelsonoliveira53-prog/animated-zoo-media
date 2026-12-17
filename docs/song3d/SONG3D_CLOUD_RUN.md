# 3D song Short: cloud build (one a day, 3:30 PM slot)

Owner, Dec 17 2026 11:33 AM, answering "Should I bring 3D song Shorts back, one a day at 3:30 PM?": "Bring them back" / "Bring the m back buit not produced locally".
So every new 3D song is made in the cloud with the Highfield connector (generation) and the Higgsfield sandbox (`sandbox_exec`: ffmpeg, checks).
NOTHING is rendered, encoded or queued on the PC for a song: no Blender, no ZooBlender job, no PC render. The PC's 6:31 AM daily run only downloads the
finished file and its thumbnail from their URLs and uploads them (docs/DAILY_RUN.md C.1).

Why this format: in the 28 days to Dec 15 the Lion song Short (185.7K views) and the Nest song Short (54.6K) brought about 72% of the channel's 333K views,
84% from suggested videos (Claude Doc "Google Vids episode routine for The Animated Zoo", section "3D music video Shorts").

## Gate
- Until the owner has watched ONE full cloud song Short and said yes, a finished one is "hold_review" and NOT uploaded (channel rule: a new format is uploaded only
  after he has watched one full video). With one already waiting, build nothing new. His yes: write `studio/song3d/SONG3D_APPROVED` (one line: date and his words).
- `python3 studio/upload_guard.py --next song` gives the id, title, animal, move, fact, thumbnail words, slot and `finish_as`. Use them.
- Credits: read `balance` first. Below `credit_floor` (250) make nothing and say so in the run note and to the owner (buying credits is his).

## Steps (one Short, about 25-35 minutes, about 150-250 credits)
1. Lyrics, new and original: 4 to 6 short lines, the title question as the chorus, the move from songs.json as the action line, the true fact in one line
   (read it at a trusted source today: National Geographic Kids, Britannica Kids, a zoo or aquarium page; name the source in the description).
   No borrowed tune, nursery rhyme, known character, brand, danger or sad moment.
2. Song: `generate_audio` model elevenlabs_music_v2_5 with the lyrics, cheerful kids pop, 110-125 BPM, bright ukulele, claps and xylophone, one clear child-friendly voice,
   20-30 s. Listen with the sandbox (faster-whisper): every line must be sung and understood. Redo once if not.
3. Opening picture: `generate_image` (model auto), 9:16, the channel's 3D style: "bright 3D cartoon, soft rounded shapes, soft cinematic lighting, pastel zoo
   background" + Milo (small round sky-blue bird, big shiny eyes, orange beak, yellow belly, tiny red scarf) + the animal, both facing the viewer, room at the top
   for the watermark. NO words, signs or letters in the picture (the Dec 17 sample showed a signpost with words).
4. Video: `estimate_video_cost` first, then `generate_video` model auto (Seedance 2.5), mode omni_reference, 9:16, 720p, duration = the song's length (20-30 s),
   start image = step 3, the song as audio reference, generate_audio true. Prompt: the animal does its move on the beat from the first second, Milo flies and
   dances beside it, a new angle every 3-4 s, nobody falls or is scared. (Dec 17: 12 s at 720p = 84 credits, 20 s = 140.)
5. 4K: `upscale_video` provider topaz, resolution 2160p, aspect_ratio 9:16. Write the credits it took into the run note.
6. Finish in the sandbox (`sandbox_exec`): download the 4K file (curl, result URL), check it is 2160x3840 with an audio stream and the sung words (faster-whisper),
   lay the watermark on: `curl -sf -o wm.png https://raw.githubusercontent.com/noelsonoliveira53-prog/animated-zoo-media/main/brand/zoo/watermark_short.png`,
   `ffmpeg -i in.mp4 -i wm.png -filter_complex "[0][1]overlay=(W-w)/2:H*0.06" -c:a copy -c:v libx264 -crf 16 -pix_fmt yuv420p out.mp4`
   (centred above the action, as on the lesson Shorts). Make a 6-frame contact sheet and LOOK at it (image_paths): Milo and the animal on model, nothing under the
   mark, no words in the picture. Call `media_upload` for out.mp4 before the command and PUT it in the same command (the sandbox_exec description says how);
   `media_confirm`. Keep the confirmed URL.
7. Thumbnail: `generate_image`, 9:16, the best moment, the thumbnail words from songs.json in big rounded letters (3 words at most, none of the title's words),
   no watermark. Keep its URL.
8. Plan entry in studio/upload_plan_shorts_zoo.json (pull first): file "song3d/<id>.mp4" (name only; the file lives at its URL), "format": "3d_song_short",
   title, description (2 searchable lines, the source of the fact, the kids boilerplate, LYRICS, hashtag line per studio/hashtags.py), "source_url" (step 6),
   "thumb_url" (step 7), the slot, "made_in": "cloud (Highfield)", the Highfield job ids, credits spent, and status = `finish_as`
   ("hold_review" until SONG3D_APPROVED exists, then "to_upload"). Commit "<id>: <title> (song Short <date> 3:30 PM, <status>)" and push.
9. Tell the owner in one line what was made, with the confirmed URL, while the format waits for his yes.

Never: copy a real song's words or tune, show a known character, put "AI" in a title or description, publish now, or build anything on the PC.
