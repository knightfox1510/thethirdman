# Host "Third": prompt pack (ChatGPT + Gemini)

Goal: one invented, recurring, stylised-3D host for thumbnails, reaction corners and the first line of Shorts. Nobody real: no player likeness, no team kit, no logos. Drop the finished PNGs in `data/host/in/` (names below) and tell Claude; it cuts them out and builds the templates.

## 0. Rules for every prompt
- Say "stylised 3D animated-film look". Do not name a studio or a real person.
- Never ask for "like Kohli / Dhoni / any player". Do not describe a beard-and-quiff combo, a national kit, or any logo. The jersey is plain navy.
- Always ask for a plain, flat, light-grey background (so cutout.py works) and the head and shoulders centred with margin around them. The Indian-ground scene is a separate prompt.
- Ask for 3:2 landscape for thumbnails (1536x1024) and 9:16 portrait for Reels.

## 1. Character bible (paste at the start of every chat)
> Character bible, "Third", a fictional cricket-show host, do not change between images:
> Man in his mid-forties, warm brown skin, oval face, slightly large expressive dark-brown eyes, thick dark eyebrows, short swept-back dark hair with grey at the temples, a short salt-and-pepper stubble beard with a neat moustache, a small gap between the front teeth, slightly large ears. Wears a dark-navy denim jacket over a black t-shirt, with a small enamel pin on the lapel shaped like a single cricket stump with two bails. Friendly, clever, a little cheeky. Stylised 3D animated-film look: soft subsurface skin shading, detailed hair strands, stitched fabric texture, cinematic soft key light with a faint warm rim light on the right. Not a real person, no resemblance to any real person.

## 2. Hero image (run first, regenerate until you love the face)
> Using the character bible, a head-and-shoulders portrait of Third looking straight at camera with a confident, slightly cheeky half-smile, eyebrows relaxed, mouth closed. Plain flat light-grey background, no scenery, no text, no logos. 3:2 landscape, face large in frame, space on both sides.

Pick one. This is the reference for everything below.

## 3. Expression set (one prompt per image; attach the hero image every time)
ChatGPT: attach the hero image and say "same character, same jacket, same lighting, same background". Gemini: attach it and start with "Edit this image:". Always repeat the grey background line.

Base text:
> Same character as the attached image (identical face, hair, beard, jacket, pin, lighting, plain flat light-grey background, head and shoulders, 3:2). Change only the expression:

Then one of:
| file name | expression |
|---|---|
| `smirk.png` | one corner of the mouth raised, one eyebrow raised, a knowing look straight at camera |
| `shock.png` | eyes wide open, both eyebrows high, mouth open in disbelief, head pulled back slightly |
| `think.png` | eyes looking up and to the side, one eyebrow lowered, lips pursed, one hand scratching the chin |
| `busted.png` | eyebrows pulled together, eyes narrowed, mouth flat with a slight downward curve, a "really?" look |
| `laugh.png` | big open-mouth laugh, eyes crinkled, head tipped back a little |
| `point.png` | pointing at the camera with his right index finger, one eyebrow raised, confident grin |
| `cheer.png` | both fists raised, big happy grin, eyes bright |
| `facepalm.png` | one hand covering his forehead, eyes closed, a pained half-smile |

## 4. Stadium scene (for Reels and long-video intros)
> Using the character bible, a vertical 9:16 image of Third standing on the grass at the edge of a cricket ground at dusk, in a plain navy training jersey and cap (no logos, no team name, no flag). Stands in soft blur behind him, floodlights glowing, warm sky. He holds a cricket bat resting on his shoulder and grins at camera. Stylised 3D animated-film look, shallow depth of field.

Save as `stadium.png`.

## 5. Thumbnail-ready crops
After the set exists, ask for these variants if needed:
> Same character, tight close-up on the face filling most of the frame, extreme expression: (shock / smirk), plain flat light-grey background, 3:2.

Save as `face_shock.png`, `face_smirk.png`.

## 6. Talking clips (optional, Gemini / Veo, 5-8 s)
Attach `smirk.png`:
> Animate this exact character. He looks at camera and says, in a warm, dry, amused voice: "<one line from the script>". Natural lip-sync, subtle head movement, blinks, small eyebrow raises on stressed words. Static camera, no cuts, no background change, no text on screen.

Use this only for the opening line of a Short (the spoken hook) or a sign-off. Our narration voice is ElevenLabs, so for most beats we use stills; if a talking clip is used, Claude can overlay our narration or keep the clip's audio, your call.

## 7. Consistency tips
- Keep everything in one chat so the model remembers him; start a new chat only with the hero image and the bible attached.
- If the face drifts, re-attach the hero image and say "match the face of the attached image exactly".
- If a tool refuses because it thinks he resembles a person, make him slightly older or add round glasses; the rest stays the same. Do not add celebrity features.
- Do not paste any player's name into these prompts.

## 8. What you send back
`data/host/in/`: `hero.png`, the expression files above, `stadium.png`, and any face close-ups. Claude then cuts them out (`cutout.py`), builds the reaction-corner and speech-bubble scenes, and makes the thumbnail v2 templates, starting with Ep20.
