"""Voice a line with the channel narrator and keep the per-character timing for the host's mouth.
python3 host3d/speak.py "<text>" <out.mp3>   (needs XI_KEY; writes <out>.align.json)"""
import sys, os, json, base64, urllib.request
VOICE = "siw1N9V8LmYeEWKyWBxv"  # Ruhaan, same as engine.py
def speak(text, out):
    body = {"text": text, "model_id": "eleven_multilingual_v2", "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True}}
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128", json.dumps(body).encode(),
                                 {"xi-api-key": os.environ["XI_KEY"], "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=120))
    open(out, "wb").write(base64.b64decode(r["audio_base64"]))
    a = r.get("alignment") or r.get("normalized_alignment")
    json.dump({"text": text, "chars": a["characters"], "start": a["character_start_times_seconds"], "end": a["character_end_times_seconds"]}, open(out + ".align.json", "w"))
if __name__ == "__main__":
    speak(sys.argv[1], sys.argv[2])
