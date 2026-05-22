import os
import json
import re
from dotenv import load_dotenv
import google.generativeai as genai

from app.prompts import SYSTEM_PROMPT

load_dotenv()

genai.configure(api_key=os.getenv("AIzaSyCVis5MSUzlbKNYlns4tJGDm_EUGh_vKqA"))

model = genai.GenerativeModel("gemini-1.5-flash")


def generate_workflow(user_prompt):

    final_prompt = f"""
    {SYSTEM_PROMPT}

    User Request:
    {user_prompt}
    """

    try:
        response = model.generate_content(final_prompt)
        text = response.text.strip()

        print("RAW GEMINI RESPONSE:", text)

        match = re.search(r'\{.*\}', text, re.DOTALL)

        if not match:
            return {
                "trigger": "Unknown Trigger",
                "actions": ["Could not parse Gemini response"]
            }

        workflow_json = json.loads(match.group())

        workflow_json.setdefault("trigger", "Unknown Trigger")
        workflow_json.setdefault("actions", [])

        print("PARSED WORKFLOW:", workflow_json)

        return workflow_json

    except Exception as e:
        print("ERROR:", str(e))
        return {
            "trigger": "Error",
            "actions": [str(e)]
        }