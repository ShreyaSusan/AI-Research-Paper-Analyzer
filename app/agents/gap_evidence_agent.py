import json
import os

from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()


class GapEvidenceAgent:

    @staticmethod
    def explain(
        gap_title: str,
        gap_description: str,
        evidence: list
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

Research Gap:
{gap_title}

Gap Description:
{gap_description}

Supporting Evidence:
{json.dumps(evidence, indent=2)}

Explain:

1. Why this gap exists
2. Which papers support it
3. What evidence supports the gap

Return only a concise explanation.
"""

        response = agent.run(
            prompt
        )

        return response.content.strip()