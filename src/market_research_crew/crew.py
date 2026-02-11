from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task, before_kickoff
from market_research_crew.tools.serper_search_tool import serper_company_search
import os

# Configure LLM
llm = LLM(
    model="gemini/gemini-2.5-flash",
    temperature=0.3
)


@CrewBase
class MarketResearchCrew():
    """MarketResearchCrew crew"""
    
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'
    
    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'],
            tools=[serper_company_search],
            llm=llm,
            verbose=True,
            max_iter=1,  # Restrict to 1 iteration - tool will be used only once
            allow_delegation=False  # Prevent delegation to other agents
        )
    
    @agent
    def analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['analyst'],
            llm=llm,
            verbose=True,
            max_iter=1,  # Restrict to 1 iteration
            allow_delegation=False  # Prevent delegation
        )
    
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'],
        )
    
    @task
    def analyst_task(self) -> Task:
        return Task(
            config=self.tasks_config['analysis_task'],
            output_file='output/market_research_report.md'
        )
    
    @crew
    def crew(self) -> Crew:
        """Creates the MarketResearchCrew crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
