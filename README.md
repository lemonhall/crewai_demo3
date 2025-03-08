
uv python install cpython-3.12.8-windows-x86_64-none

先用uv安装小于3.13版本的python

uv init crewai_demo3 --python 3.12.8

uv venv

.venv\Scripts\activate

llm = LLM(model="volcengine/ep-20250204220334-l2q5g", 
          api_key="xxxxxxxxxxxxxx")

然后火山引擎是这么搞

uv add crewai

uv add crewai[tools]

uv init --python 3.12.8