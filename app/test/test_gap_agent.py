from app.agents.gap_agent import GapAgent


sample_analyses = [
    {
        "paper_id": "paper_1",
        "summary": "Transformer based gap detection",
        "methodology": "Transformer model",
        "limitations": [
            "Small dataset",
            "Single domain"
        ]
    },
    {
        "paper_id": "paper_2",
        "summary": "LLM based gap detection",
        "methodology": "Large language model",
        "limitations": [
            "No benchmark dataset",
            "Small dataset"
        ]
    }
]

result = GapAgent.generate_gaps(
    sample_analyses
)

print(result)