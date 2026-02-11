#!/usr/bin/env python
import sys
import os
from market_research_crew.crew import MarketResearchCrew


def run():
    """
    Run the crew.
    """
    inputs = {
        'company_domain': 'microsoft.com'
    }
    
    # Create output directory if it doesn't exist
    os.makedirs('output', exist_ok=True)
    
    print(f"\n{'='*60}")
    print(f"Starting Market Research Crew")
    print(f"Company: {inputs['company_domain']}")
    print(f"{'='*60}\n")
    
    try:
        MarketResearchCrew().crew().kickoff(inputs=inputs)
        print(f"\n{'='*60}")
        print(f"Market Research Crew completed successfully!")
        print(f"Report saved to: output/market_research_report.md")
        print(f"{'='*60}\n")
    except Exception as e:
        print(f"\n{'='*60}")
        print(f"Error running crew: {str(e)}")
        print(f"{'='*60}\n")
        raise e


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "company_domain": "microsoft.com"
    }
    try:
        MarketResearchCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        MarketResearchCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "company_domain": "microsoft.com"
    }
    try:
        MarketResearchCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    run()
