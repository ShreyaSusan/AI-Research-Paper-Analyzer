import json
import os

from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()


class PaperAnalysisAgent:

    @staticmethod
    def analyze(
        paper_text: str
    ):

        agent = Agent(
            model=Groq(
                id="llama-3.3-70b-versatile",
                api_key=os.getenv("GROQ_API_KEY")
            ),
            markdown=False
        )

        prompt = f"""
You are an expert research paper analyst.

Analyze the following research paper.

Return ONLY valid JSON.

Required format:

{{
    "summary": "",
    "methodology": "",
    "limitations": [],
    "future_work": [],
    "keywords": []
}}

Do not add explanations.
Do not add markdown.
Do not use ```json.
Return only the JSON object.

Paper:

{paper_text}
"""

        response = agent.run(prompt)

        try:
            return json.loads(response.content)

        except Exception:
            print("Invalid JSON returned:")
            print(response.content)
            raise
        