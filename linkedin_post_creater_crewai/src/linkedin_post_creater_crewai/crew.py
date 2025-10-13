from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew

@CrewBase
class LinkedInPostCreatorCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def idea_agent(self) -> Agent:
        return Agent(config=self.agents_config["idea_agent"], verbose=True)

    @agent
    def writer_agent(self) -> Agent:
        return Agent(config=self.agents_config["writer_agent"], verbose=True)

    @agent
    def optimizer_agent(self) -> Agent:
        return Agent(config=self.agents_config["optimizer_agent"], verbose=True)

    @task
    def idea_task(self) -> Task:
        return Task(config=self.tasks_config["idea_task"])

    @task
    def write_task(self) -> Task:
        return Task(config=self.tasks_config["write_task"])

    @task
    def optimize_task(self) -> Task:
        return Task(config=self.tasks_config["optimize_task"])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,  # one after another
            verbose=True,
        )
