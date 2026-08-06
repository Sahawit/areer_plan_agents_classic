import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from career_plan_agents_classic.tools.bow_tool import extract_bag_of_words  # นำเข้า Bag-of-Words Tool

# ดึงชื่อโมเดลจาก .env (หากไม่มีจะใช้ gemini-2.0-flash หรือ gemini-1.5-flash ซึ่งเปิดใช้งานได้เสถียร)
MODEL = os.getenv("MODEL", "gemini/gemini-2.0-flash")

# กำหนดคลาส LLM สำหรับใช้งานร่วมกับ Gemini
gemini_llm = LLM(
    model=MODEL,
    temperature=0.3,
)

@CrewBase
class CareerPlanAgents:
    """Career Plan Agents crew."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def career_profile_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["career_profile_analyst"],
            llm=gemini_llm, 
            tools=[extract_bag_of_words],  # ผูกเครื่องมือ Bag-of-Words เข้ากับ Agent วิเคราะห์โปรไฟล์
            verbose=True,
        )

    @agent
    def qualification_gap_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["qualification_gap_analyst"],
            llm=gemini_llm, 
            verbose=True,
        )

    @agent
    def development_plan_designer(self) -> Agent:
        return Agent(
            config=self.agents_config["development_plan_designer"],
            llm=gemini_llm, 
            verbose=True,
        )

    @agent
    def self_assessment_coach(self) -> Agent:
        return Agent(
            config=self.agents_config["self_assessment_coach"],
            llm=gemini_llm, 
            verbose=True,
        )

    @task
    def analyze_profile_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_profile_task"],
        )

    @task
    def analyze_gap_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_gap_task"],
        )

    @task
    def create_development_plan_task(self) -> Task:
        return Task(
            config=self.tasks_config["create_development_plan_task"],
        )

    @task
    def write_final_report_task(self) -> Task:
        return Task(
            config=self.tasks_config["write_final_report_task"],
            output_file="output/career_plan_report.md",
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            max_rpm=2,  # ชะลออัตราส่งคำขอเพื่อไม่ให้เกิน Rate Limit ของ Gemini Free Tier
        )