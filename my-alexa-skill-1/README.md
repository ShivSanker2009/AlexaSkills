# FILE: /my-alexa-skill/my-alexa-skill/README.md
# This file contains documentation for the my-alexa-skill project.

# my-alexa-skill

This is an Alexa skill project named "my-alexa-skill". It is designed to demonstrate how to create a simple Alexa skill using Python.

## Project Structure

```
my-alexa-skill
├── src
│   ├── main.py          # Entry point of the Alexa skill
│   └── skill
│       └── __init__.py  # Skill's handlers implementation
├── requirements.txt      # Required libraries
└── README.md             # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd my-alexa-skill
   ```

2. Install the required libraries:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the skill locally, execute the following command:
```
python src/main.py
```

## Features

- LaunchRequestHandler: Handles the launch of the skill.
- HelloWorldIntentHandler: Responds with a greeting message.
- FallbackIntentHandler: Provides a fallback response for unrecognized intents.

## License

This project is licensed under the MIT License.