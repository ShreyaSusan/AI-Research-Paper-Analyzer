import json
import os

from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()


class ComparisonAgent:

    @staticmethod
    def compare(
        analyses: list[dict]
    ):

        agent = Agent(
            model=Groq(
                id="llama-3.3-70b-versatile",
                api_key=os.getenv("GROQ_API_KEY")
            ),
            markdown=False
        )

        prompt = f"""
You are an expert research analyst.

Compare the following research papers.

Focus on:

1. Methodologies used
2. Common limitations
3. Future research directions

Return ONLY valid JSON.

Format:

{{
    "methodology_comparison": "",
    "limitation_comparison": "",
    "future_work_comparison": ""
}}

Do not add explanations.
Do not add markdown.
Do not use ```json.
Return only the JSON object.

Paper Analyses:

{json.dumps(analyses, indent=2)}
"""

        response = agent.run(prompt)

        cleaned = (
            response.content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        return json.loads(cleaned)