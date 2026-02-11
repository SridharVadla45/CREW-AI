import os
import requests
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class SerperSearchInput(BaseModel):
    """Input schema for SerperSearchTool."""
    query: str = Field(..., description="The search query to execute")


class SerperCompanySearchTool(BaseTool):
    name: str = "Company Research Search Tool"
    description: str = (
        "A comprehensive web search tool for researching companies. "
        "Use this tool to search for company information, market data, competitors, "
        "recent news, and other business intelligence. "
        "Provide a detailed search query to get the most relevant results."
    )
    args_schema: Type[BaseModel] = SerperSearchInput

    def _run(self, query: str) -> str:
        """
        Execute a web search using Serper API.
        
        Args:
            query: The search query string
            
        Returns:
            Formatted search results as a string
        """
        api_key = os.getenv("SERPER_API_KEY")
        
        if not api_key:
            return (
                "Error: SERPER_API_KEY not found in environment variables. "
                "Please set your API key in the .env file."
            )
        
        url = "https://google.serper.dev/search"
        
        payload = {
            "q": query,
            "num": 10  # Get top 10 results for comprehensive research
        }
        
        headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            
            results = response.json()
            
            # Format the results
            formatted_results = self._format_results(results)
            return formatted_results
            
        except requests.exceptions.RequestException as e:
            return f"Error executing search: {str(e)}"
    
    def _format_results(self, results: dict) -> str:
        """
        Format the API results into a readable string.
        
        Args:
            results: The JSON response from Serper API
            
        Returns:
            Formatted string with search results
        """
        formatted = "Search Results:\n\n"
        
        # Add answer box if available (often contains company overview)
        if "answerBox" in results:
            answer = results["answerBox"]
            if "answer" in answer:
                formatted += f"Quick Answer: {answer['answer']}\n\n"
            elif "snippet" in answer:
                formatted += f"Featured Snippet: {answer['snippet']}\n\n"
        
        # Add knowledge graph if available (company information)
        if "knowledgeGraph" in results:
            kg = results["knowledgeGraph"]
            formatted += "Company Information:\n"
            if "title" in kg:
                formatted += f"Name: {kg['title']}\n"
            if "type" in kg:
                formatted += f"Type: {kg['type']}\n"
            if "description" in kg:
                formatted += f"Description: {kg['description']}\n"
            if "attributes" in kg:
                for key, value in kg["attributes"].items():
                    formatted += f"{key}: {value}\n"
            formatted += "\n"
        
        # Add organic search results
        if "organic" in results:
            formatted += "Detailed Results:\n\n"
            for i, result in enumerate(results["organic"], 1):
                title = result.get("title", "No title")
                link = result.get("link", "")
                snippet = result.get("snippet", "No description")
                
                formatted += f"{i}. {title}\n"
                formatted += f"   URL: {link}\n"
                formatted += f"   {snippet}\n\n"
        
        # Add related searches if available
        if "relatedSearches" in results:
            formatted += "Related Searches:\n"
            for search in results["relatedSearches"][:5]:
                formatted += f"- {search.get('query', '')}\n"
        
        return formatted


# Create an instance of the tool for import
serper_company_search = SerperCompanySearchTool()
