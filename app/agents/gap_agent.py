import json
import os

from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()


class GapAgent:

    @staticmethod
    def generate_gaps(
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

You will receive analyses from multiple research papers.

Identify meaningful research gaps.

Return ONLY valid JSON.

Format:

[
    {{
        "title": "",
        "description": "",
        "explanation": "",
        "supporting_papers": []
    }}
]

Paper Analyses:

{json.dumps(analyses, indent=2)}
"""

        response = agent.run(prompt)

        return json.loads(
            response.content
        )