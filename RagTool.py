from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import agent
from crewai_tools import RagTool

import os

# 设置环境变量（必须在导入OpenTelemetry库之前）
os.environ['OTEL_SDK_DISABLED'] = 'true'  # 注意值是字符串'true'

#从环境变量取一下火山引擎的KEY出来
huoshan_key = os.getenv("HUOSHAN_API_KEY")

#litellm初始化火山引擎的方法
llm = LLM(model="volcengine/ep-20250204220334-l2q5g", 
          api_key=huoshan_key,temperature=0)


# Create a RAG tool with custom configuration
config = {
    "embedder": {
        "provider": "ollama",
        "config": {
            "model": "bge-m3:latest",
        }
    }
}

# Initialize the tool and add content
rag_tool = RagTool(llm=llm,config=config)
rag_tool.add(data_type="web_page", source="https://docs.crewai.com")

# 定义 Project 类（关键修复点）
class MyProject():
    def __init__(self):
        super().__init__()
        # 定义 agents 配置（必须）
        self.agents_config = {
            "knowledge_expert": {
                "role": "知识专家",
                "goal": "准确回答关于 CrewAI 的问题",
                "backstory": "你是一个擅长使用 RAG 工具的技术文档专家",
                "verbose": True
            }
        }
    @agent  # 装饰器现在在 Project 类中
    def knowledge_expert(self) -> Agent:
        return Agent(
            config=self.agents_config["knowledge_expert"],
            allow_delegation=False,
            tools=[rag_tool],  # 使用全局 rag_tool
            llm=llm  # 显式传递 LLM
        )


# 初始化项目
project = MyProject()
knowledge_agent = project.knowledge_expert()  # 正确获取 Agent 实例

task = Task(
    description="Answer the following questions about the crewai: {question}",
    expected_output="An answer to the question.",
    agent=knowledge_agent,
)

crew = Crew(
    agents=[knowledge_agent],
    tasks=[task],
    verbose=True,
    process=Process.sequential,
)

result = crew.kickoff(inputs={"question": "用中文回答，crewai支持解析docx么？"})