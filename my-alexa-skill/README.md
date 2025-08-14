# My Alexa Skill

This project is an Alexa skill that responds with a "Hello World" message when invoked.

## Project Structure

```
my-alexa-skill
├── src
│   ├── main.py
│   └── intents
│       └── hello_world_intent.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/my-alexa-skill.git
   cd my-alexa-skill
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the skill, you will need to deploy it to the Alexa Developer Console and configure the endpoint to point to your AWS Lambda function or your local development environment.

Once set up, you can invoke the skill by saying "Alexa, open my skill" and it will respond with a "Hello World" message.