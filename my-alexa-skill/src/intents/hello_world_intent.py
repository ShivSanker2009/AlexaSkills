def handle_hello_world_intent(handler_input):
    speech_text = "Hello, World!"
    
    return handler_input.response_builder.speak(speech_text).set_should_end_session(True).response