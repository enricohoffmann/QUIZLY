from google import genai
from quiz_app.models import Quiz


prompt = (
    "Based on the transcript, create exactly 10 quiz questions "
    "with 4 distinct answer options each. "
    "Each question must have exactly one correct answer. "
    "Ensure that all answer options are clearly distinguishable. "
    "Avoid ambiguous questions. "
    "Use only information contained in the transcript. "
    "Generate the entire quiz in German."
)

with open("transcript.txt", "r", encoding="utf8") as file:
    transcript = file.read()

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input=f"{prompt}\n\nTranscript:\n{transcript}",
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": Quiz.model_json_schema() 
    }
)

quiz = Quiz.model_validate_json(interaction.output_text)
print(quiz.model_dump_json(indent=4))