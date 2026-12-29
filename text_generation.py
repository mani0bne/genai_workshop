from google import genai
from dotenv import load_dotenv
import json

load_dotenv()

client = genai.Client()

response = client.models.generate_content(
    model = "gemini-3.8-flash",
    contents= "Generate five java interview questions wwhich are beginner friendly",
    config = {
        'response_mime_type' : 'application/json'
    }
)
res = json.loads(response.text)
print(json.dumps(res, indent=4))

