#!/usr/bin/env python3
"""Generate audio files for all 100 cards using Edge TTS (zh-CN-XiaoxiaoNeural)."""

import asyncio
import os
import re
import edge_tts

VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "-15%"
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "public", "audio")
CARDS_JS = os.path.join(os.path.dirname(__file__), "..", "src", "data", "cards.js")


def parse_cards():
    with open(CARDS_JS, "r", encoding="utf-8") as f:
        content = f.read()
    cards = []
    pattern = r"\{\s*char:\s*'([^']+)'.*?audioText:\s*'([^']+)'"
    for m in re.finditer(pattern, content, re.DOTALL):
        cards.append((m.group(1), m.group(2)))
    return cards


def clean_audio_text(audio_text):
    """Remove pinyin, keep only Chinese parts with pauses."""
    parts = [p.strip() for p in re.split(r"[，,]", audio_text) if p.strip()]
    pinyin_re = re.compile(r"[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]")
    zh_parts = [p for p in parts if not pinyin_re.search(p)]
    if not zh_parts:
        zh_parts = parts
    # Join with pause markers (。forces a longer pause in TTS)
    return "。".join(zh_parts)


async def generate_one(char, audio_text, sem):
    async with sem:
        output_path = os.path.join(OUTPUT_DIR, f"{char}.mp3")
        text = clean_audio_text(audio_text)
        communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
        await communicate.save(output_path)
        print(f"  done {char}: {text}")


async def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    cards = parse_cards()
    print(f"Found {len(cards)} cards, generating audio...")

    sem = asyncio.Semaphore(5)
    tasks = [generate_one(char, text, sem) for char, text in cards]
    await asyncio.gather(*tasks)
    print(f"\nAll done! Files in {OUTPUT_DIR}")


if __name__ == "__main__":
    asyncio.run(main())
