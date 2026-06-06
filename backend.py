import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def get_completion_from_messages(messages, level ,
                                 model="gemini-2.5-flash",
                                 temperature=0):

    prompt = "\n".join(
        f"{msg['role']}: {msg['content']}"
        for msg in messages
    )

    prompt += f"\nCurrent Hint Level: {level}"


    for i in range(3):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=temperature
                )
            )
            return response.text

        except Exception as e:
            if "503" in str(e):
                continue
            else:
                return "⚠️ Server error occurred. Please try again."

    return "⚠️ AI is busy. Please try again in a few seconds."






    # response = client.models.generate_content(
    #     model=model,
    #     contents=prompt,
    #     config=types.GenerateContentConfig(
    #         temperature=temperature
    #     )
    # )

    # return response.text


def get_response(messages , level):
    return get_completion_from_messages(messages , level)