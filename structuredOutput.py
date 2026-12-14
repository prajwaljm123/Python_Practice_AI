from pydantic import BaseModel, Field
from google import genai
from dotenv import load_dotenv
from google.genai import types
load_dotenv()
client=genai.Client()

class Recipe(BaseModel):
    title: str  =Field(min_length=3,max_length=10)
    ingredients: list[str]
    cooking_time: int
    calories: int
    
    
response=client.models.generate_content(
    model="gemini-3.6-flash",
    contents="generate a simple dal recipe",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Recipe,
    )
)

print(response.text)

if response.text is not None:
    recipe = Recipe.model_validate_json(response.text)

    print(recipe.title)
    print(recipe.ingredients)
    print(recipe.cooking_time)
    print(recipe.calories)
else:
    print("No response generated")
    