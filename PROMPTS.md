# Image generation prompts

All four keyframe images were generated with Muse's image generation
(vertical 9:16, 1152x2048). The character description is identical in
every prompt, word for word, so Astra stays on-model across shots.

Character lock (used verbatim everywhere):
> Astra, a young hooded traveller with silver-white hair, a flowing
> violet cloak with gold trim and a glowing amber sigil on her forehead

## scene1-ridge.webp — opening and closing shot

> Vertical 9:16 illustration, 80s New Age space magic fantasy,
> airbrushed retro poster art: Astra, a young hooded traveller with
> silver-white hair, a flowing violet cloak with gold trim and a glowing
> amber sigil on her forehead, stands silhouetted on a chrome crystal
> ridge under a vast pink and teal nebula sky, glowing golden sigils
> float in the air, stars twinkling, dreamy synthwave light, no text,
> no watermark

## scene2-sigil.webp

> Vertical 9:16 illustration, 80s New Age space magic fantasy,
> airbrushed retro poster art: the same hooded traveller Astra from the
> reference image, silver-white hair, flowing violet cloak with gold
> trim, glowing amber sigil on her forehead, raises one hand and a large
> golden glowing sigil ignites in her palm, light rays, pink and teal
> nebula sky behind her, chrome crystals at her feet, dreamy synthwave
> light, no text, no watermark

## scene3-monoliths.webp

> Vertical 9:16 illustration, 80s New Age space magic fantasy,
> airbrushed retro poster art: the same hooded traveller Astra from the
> reference image, silver-white hair, flowing violet cloak with gold
> trim, glowing amber sigil on her forehead, walks between towering
> chrome monoliths and floating geometric shapes under a pink and teal
> nebula sky, glowing golden sigils drift in the air, small in frame,
> sense of wonder, dreamy synthwave light, no text, no watermark

## scene4-face.webp

> Vertical 9:16 illustration, 80s New Age space magic fantasy,
> airbrushed retro poster art: close-up portrait of the same hooded
> traveller Astra from the reference image, silver-white hair, violet
> hood with gold trim, glowing amber sigil on her forehead, eyes closed
> in serene concentration, face half-lit by warm golden sigil light,
> soft pink and teal nebula glow behind her, stars, dreamy synthwave
> light, no text, no watermark

## Honest note on how the video was made

Muse's built-in video generation is region-blocked for this account
(HTTP 403 `video_not_available`), so no generated video clip was used.
The video is built from these four generated stills with ffmpeg: slow
Ken Burns zooms and pans, fades between shots, original TTS narration
and an original synth pad synthesized from sine waves (see
`build_video.py`). Every frame of the video is a frame of a shot that
plays, and every still in `keyframes.jpg` comes from the finished
video with the kit's exact commands.
