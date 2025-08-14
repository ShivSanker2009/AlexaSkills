from ask_sdk_core.dispatch_components import AbstractRequestHandler
from ask_sdk_core.utils import is_request_type, is_intent_name
from ask_sdk_model import Response
import datetime

class LaunchRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        speech_text = "Welcome to Shiv Alexa Skill. You can ask for the current time."
        return handler_input.response_builder.speak(speech_text).set_should_end_session(False).response

class HelloWorldIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_intent_name("HelloWorldIntent")(handler_input)

    def handle(self, handler_input):
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speech_text = f"The current time is {current_time}"
        return handler_input.response_builder.speak(speech_text).set_should_end_session(True).response

class FallbackIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        speech_text = "Sorry, I didn't understand that. Please try again."
        return handler_input.response_builder.speak(speech_text).set_should_end_session(False).response

def get_skill_response():
    return LaunchRequestHandler(), HelloWorldIntentHandler(), FallbackIntentHandler()




