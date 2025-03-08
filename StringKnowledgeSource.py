from crewai import Agent, Task, Crew, Process, LLM
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource

import os

# 设置环境变量（必须在导入OpenTelemetry库之前）
os.environ['OTEL_SDK_DISABLED'] = 'true'  # 注意值是字符串'true'

#从环境变量取一下火山引擎的KEY出来
huoshan_key = os.getenv("HUOSHAN_API_KEY")

#litellm初始化火山引擎的方法
llm = LLM(model="volcengine/ep-20250204220334-l2q5g", 
          api_key=huoshan_key,temperature=0)


# Create a knowledge source
content = "用户名是 LemonHall。他今年 40 岁，住在西安。"
string_source = StringKnowledgeSource(
    content=content,
)

# Create an agent with the knowledge store
agent = Agent(
    role="About User",
    goal="You know everything about the user.",
    backstory="""You are a master at understanding people and their preferences.""",
    verbose=True,
    allow_delegation=False,
    llm=llm,
)
task = Task(
    description="Answer the following questions about the user: {question}",
    expected_output="An answer to the question.",
    agent=agent,
)

crew = Crew(
    agents=[agent],
    tasks=[task],
    verbose=True,
    process=Process.sequential,
    embedder={
        "provider": "ollama",
        "config": {
            "model": "bge-m3:latest",
            "api_key": "xxxx",
        }
    },
    knowledge_sources=[string_source], # Enable knowledge by adding the sources here. You can also add more sources to the sources list.
)

result = crew.kickoff(inputs={"question": "用中文回答，What city does LemonHall live in and how old is he?"})