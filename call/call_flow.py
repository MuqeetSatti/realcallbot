from voice.tts import speak
from voice.stt import listen
from scripts.medicare_script import SCRIPT_FLOW
from logger import log


class CallEngine:

    def is_yes(self, text):
        yes_words = ["yes", "yeah", "yep", "correct", "right"]
        return text and any(word in text for word in yes_words)

    def is_no(self, text):
        no_words = ["no", "nope", "not", "don't"]
        return text and any(word in text for word in no_words)

    def ask_question(self, key, must_be_yes=False):
        speak(SCRIPT_FLOW[key])

        retries = 0
        while retries < 3:
            user_input = listen()

            if user_input:
                if must_be_yes:
                    if self.is_yes(user_input):
                        return True
                    if self.is_no(user_input):
                        return False
                    speak("Please answer yes or no.")
                else:
                    return user_input
            else:
                speak("I didn't catch that.")
                retries += 1

        speak("No response detected. Ending the call.")
        log("Call ended due to no response.")
        return None

    def start_call(self):

        log("Call Started")

        # Step 1: Greeting
        response = self.ask_question("greeting")
        if response is None:
            return

        # Step 2: Medicare Part A & B
        eligible = self.ask_question("intro_all", must_be_yes=True)

        if eligible is None:
            return

        if not eligible:
            speak("Sorry, you do not qualify at this time. Thank you for your time.")
            log("User not eligible.")
            return

        # Step 3: Transfer
        speak(SCRIPT_FLOW["transfer"])
        log("Call transferred successfully.")
        speak("Call completed successfully.")