def lambda_handler(event, context):
    # Import the necessary modules
    from ask_sdk_core.dispatch_components import AbstractRequestHandler, AbstractSkillBuilder
    from ask_sdk_core.dispatch_components import SkillBuilder
    from ask_sdk_core.dispatch_components import AbstractRequestInterceptor
    from ask_sdk_core.dispatch_components import AbstractResponseInterceptor
    from ask_sdk_core.dispatch_components import AbstractExceptionHandler
    from ask_sdk_core.dispatch_components import AbstractResponseInterceptor
    from ask_sdk_core.dispatch_components import AbstractRequestInterceptor
    from ask_sdk_core.dispatch_components import AbstractResponseInterceptor
    from ask_sdk_core.dispatch_components import AbstractExceptionHandler
    from intents.hello_world_intent import handle_hello_world_intent

    # Define the skill builder
    sb = SkillBuilder()

    # Register the intent handler
    sb.add_request_handler(handle_hello_world_intent)

    # Lambda handler
    return sb.lambda_handler()(event, context)