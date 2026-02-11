# Market Research Crew

## Assignment 1: 2-Agent CrewAI System for Company Research

This project implements a CrewAI-based market research system that takes a company domain as input, conducts comprehensive research using web search tools, and generates a strategic market research report.

## Features

- **2 AI Agents:**
  - **Researcher Agent**: Senior Market Research Analyst that gathers comprehensive company information
  - **Analyst Agent**: Strategic Business Analyst that creates strategic insights and recommendations

- **Automated Research**: Uses web search to gather:
  - Company overview
  - Products and services
  - Target market and customer base
  - Recent news and developments
  - Competitive landscape

- **Strategic Analysis**: Produces:
  - Executive summary
  - SWOT analysis
  - Strategic recommendations

- **Output**: Generates a well-structured Markdown report saved to the output directory

## Project Structure

```
crew-ai/
├── src/
│   └── market_research_crew/
│       ├── __init__.py
│       ├── crew.py              # Main crew definition
│       ├── main.py              # Execution script
│       ├── config/
│       │   ├── agents.yaml      # Agent configurations
│       │   └── tasks.yaml       # Task configurations
│       └── tools/
│           ├── __init__.py
│           └── serper_search_tool.py  # Custom search tool
├── output/                      # Generated reports
├── .env.example                 # Environment variables template
└── requirements.txt             # Python dependencies
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up API Keys

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Then edit `.env` and add your API keys:

```
SERPER_API_KEY=your_serper_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

**Getting API Keys:**
- **Serper API**: Sign up at https://serper.dev/ for web search functionality
- **Gemini API**: Get your key from https://aistudio.google.com/app/apikey

### 3. Run the Crew

```bash
cd src/market_research_crew
python main.py
```

The crew will:
1. Accept the company domain (default: salesforce.com)
2. Research the company using the web search tool
3. Analyze the research data
4. Generate a market research report in `output/market_research_report.md`

### 4. Customize the Company

Edit `main.py` and change the company domain in the `inputs` dictionary:

```python
inputs = {
    'company_domain': 'your-company.com'
}
```

## How It Works

### Workflow

1. **User Input**: The system accepts a company domain (e.g., salesforce.com)
2. **Web Search**: The Researcher agent uses the Serper API to fetch comprehensive company data
3. **Research Processing**: The agent organizes information into structured sections
4. **Strategic Analysis**: The Analyst agent creates SWOT analysis and recommendations
5. **Report Generation**: A Markdown report is saved to the output directory

### Agent Configuration

Both agents are configured with:
- `max_iter=1`: Restricts to 1 iteration (search tool used only once)
- `allow_delegation=False`: Prevents delegation between agents
- `process=Process.sequential`: Agents work sequentially (researcher → analyst)

### Search Strategy

The Researcher agent is instructed to use the search tool **ONLY ONCE** with a comprehensive query that covers all required areas. This ensures efficient API usage while gathering complete information.

## Output Example

The generated report includes:

```markdown
# Market Research Report: {company_domain}

## Executive Summary
[150-200 words of key findings]

## Company Overview
[300-400 words]

## Products/Services Analysis
[300-400 words]

## Target Market & Customer Base
[200-300 words]

## Recent News & Developments
[200-300 words]

## Competitive Landscape
[200-300 words]

## SWOT Analysis
### Strengths
### Weaknesses
### Opportunities
### Threats

## Strategic Recommendations
[3-5 actionable recommendations]
```

## Assignment Requirements Met

✅ **2 AI Agents**: Researcher and Analyst  
✅ **Web Search Tool**: Custom Serper API integration  
✅ **Company Research**: Comprehensive data gathering  
✅ **Strategic Analysis**: SWOT and recommendations  
✅ **Markdown Output**: Report saved to output directory  
✅ **YAML Configuration**: Agents and tasks configured via YAML  

## Troubleshooting

### API Key Issues
- Ensure your `.env` file is in the root directory
- Verify API keys are valid and have remaining credits
- Check that variable names match: `SERPER_API_KEY` and `GEMINI_API_KEY`

### Import Errors
- Make sure you're running from the correct directory
- Verify all dependencies are installed: `pip install -r requirements.txt`

### Output Not Generated
- Check that the `output/` directory has write permissions
- Look for error messages in the console output

## Technologies Used

- **CrewAI**: Multi-agent orchestration framework
- **Google Gemini**: LLM for agent reasoning and analysis
- **Serper API**: Web search functionality
- **Python**: Core programming language
- **YAML**: Configuration management
- **Pydantic**: Data validation

## License

This project is for educational purposes as part of Assignment 1.
