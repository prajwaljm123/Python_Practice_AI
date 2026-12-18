from dotenv import load_dotenv
from google import genai

load_dotenv()
client=genai.Client()

with open("document.txt","r") as f:
    Document=f.read()
    
    
prompt=f"""
here is the document :
'{Document}'
summarize this in 3 lines.
"""

try:
    response=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )
    summary=response.text
    print(summary) 
except Exception as e:
    print(f"something went wrong {e}")


