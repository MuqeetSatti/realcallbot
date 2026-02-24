# run_bot.py
from call.call_flow import CallEngine
from voice.tts import speak
from scripts.medicare_script import SCRIPT_FLOW

engine = CallEngine()
engine.start_call()