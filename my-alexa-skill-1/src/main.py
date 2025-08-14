def lambda_handler(event, context):
    from ask_sdk_core.skill_builder import SkillBuilder
    from skill import LaunchRequestHandler, HelloWorldIntentHandler, FallbackIntentHandler

    sb = SkillBuilder()

    sb.add_request_handler(LaunchRequestHandler())
    sb.add_request_handler(HelloWorldIntentHandler())
    sb.add_request_handler(FallbackIntentHandler())

    handler = sb.lambda_handler()
    return handler(event, context)