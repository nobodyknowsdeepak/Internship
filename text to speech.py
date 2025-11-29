"""
text to speech.py

Simple, pure-Python Text-to-Speech CLI using `pyttsx3` (offline).

Features:
- Speak text provided via `--text` or read from a file via `--file`.
- Save speech output to a file with `--out` (wav).
- Adjust rate and volume, list available voices.
- Interactive mode when no text args provided.

Examples:
  python "text to speech.py" --text "Hello world"
  python "text to speech.py" --file message.txt --out message.wav
  python "text to speech.py" --list-voices

Note: Install dependency with `pip install -r requirements.txt`.
"""

from __future__ import annotations
import argparse
import sys
import os
from typing import Optional

try:
	import pyttsx3
except Exception as e:
	print("Missing dependency: pyttsx3. Install with: pip install pyttsx3", file=sys.stderr)
	raise


def get_engine(rate: Optional[int] = None, volume: Optional[float] = None) -> pyttsx3.Engine:
	engine = pyttsx3.init()
	if rate is not None:
		engine.setProperty('rate', rate)
	if volume is not None:
		# pyttsx3 volume range is 0.0 to 1.0
		engine.setProperty('volume', max(0.0, min(1.0, volume)))
	return engine


def list_voices(engine: pyttsx3.Engine) -> None:
	voices = engine.getProperty('voices')
	for i, v in enumerate(voices):
		print(f"[{i}] id={v.id!r} name={v.name!r} lang={getattr(v, 'languages', None)}")


def choose_voice(engine: pyttsx3.Engine, selection: Optional[str]) -> None:
	if not selection:
		return
	voices = engine.getProperty('voices')
	# If selection is an integer index
	try:
		idx = int(selection)
		if 0 <= idx < len(voices):
			engine.setProperty('voice', voices[idx].id)
			return
	except Exception:
		pass

	# Otherwise choose first voice where selection substring matches id or name (case-insensitive)
	sel_low = selection.lower()
	for v in voices:
		if sel_low in v.id.lower() or sel_low in v.name.lower():
			engine.setProperty('voice', v.id)
			return


def speak_text(engine: pyttsx3.Engine, text: str, out: Optional[str] = None) -> None:
	# If out is provided, save to file (pyttsx3 will generally write WAV)
	if out:
		# Ensure directory exists
		out_dir = os.path.dirname(os.path.abspath(out))
		if out_dir and not os.path.exists(out_dir):
			os.makedirs(out_dir, exist_ok=True)
		engine.save_to_file(text, out)
		engine.runAndWait()
		print(f"Saved speech to: {out}")
	else:
		engine.say(text)
		engine.runAndWait()


def read_file_text(path: str) -> str:
	with open(path, 'r', encoding='utf-8') as f:
		return f.read()


def main(argv: Optional[list[str]] = None) -> int:
	p = argparse.ArgumentParser(prog='text to speech', description='Simple Python TTS using pyttsx3')
	p.add_argument('--text', '-t', help='Text to speak')
	p.add_argument('--file', '-f', help='Path to text file to read and speak')
	p.add_argument('--out', '-o', help='Save spoken audio to file (wav)')
	p.add_argument('--rate', type=int, help='Speech rate (words per minute). Typical default ~200')
	p.add_argument('--volume', type=float, help='Volume (0.0 to 1.0)')
	p.add_argument('--voice', help='Voice selection (index or substring of name/id)')
	p.add_argument('--list-voices', action='store_true', help='List available voices')
	p.add_argument('--interactive', '-i', action='store_true', help='Interactive prompt for text')
	args = p.parse_args(argv)

	engine = get_engine(rate=args.rate, volume=args.volume)

	if args.list_voices:
		list_voices(engine)
		return 0

	if args.voice:
		choose_voice(engine, args.voice)

	text_to_speak = ''
	if args.text:
		text_to_speak = args.text
	elif args.file:
		if not os.path.exists(args.file):
			print(f"Input file not found: {args.file}", file=sys.stderr)
			return 2
		text_to_speak = read_file_text(args.file)

	if text_to_speak:
		speak_text(engine, text_to_speak, out=args.out)
		return 0

	# Interactive mode: prompt user until blank line
	if args.interactive or (not args.text and not args.file):
		try:
			print('Enter text to speak. Submit an empty line to quit.')
			lines = []
			while True:
				line = input('> ')
				if line.strip() == '':
					break
				lines.append(line)
			if not lines:
				print('No text provided. Exiting.')
				return 0
			text = '\n'.join(lines)
			speak_text(engine, text, out=args.out)
			return 0
		except KeyboardInterrupt:
			print('\nInterrupted.', file=sys.stderr)
			return 1

	p.print_help()
	return 0


if __name__ == '__main__':
	raise SystemExit(main())
