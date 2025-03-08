from crewai import LLM, Agent, Task, Crew, Process
from crewai_tools import CodeInterpreterTool
import os

# 设置环境变量（必须在导入OpenTelemetry库之前）
os.environ['OTEL_SDK_DISABLED'] = 'true'  # 注意值是字符串'true'

#从环境变量取一下火山引擎的KEY出来
huoshan_key = os.getenv("HUOSHAN_API_KEY")

#litellm初始化火山引擎的方法
llm = LLM(model="volcengine/ep-20250204220334-l2q5g", 
          api_key=huoshan_key)


# 初始化工具，设置为不安全模式
code_interpreter = CodeInterpreterTool(unsafe_mode=True)

# Define an agent that uses the tool
programmer_agent = Agent(
    role="Python Programmer",
    goal="Write and execute Python code to solve problems",
    backstory="An expert Python programmer who can write efficient code to solve complex problems.",
    tools=[code_interpreter],
    verbose=True,
    llm=llm
)

# Example task to generate and execute code
coding_task = Task(
    description="写一段python程序，计算20*31等于多少",
    expected_output="",
    agent=programmer_agent,
)

# Create and run the crew
crew = Crew(
    agents=[programmer_agent],
    tasks=[coding_task],
    verbose=True,
    process=Process.sequential,
)
result = crew.kickoff()