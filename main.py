from agents import Runner, set_tracing_disabled, function_tool
from my_agent.my_agent import agent

set_tracing_disabled(True)

# Define a Python funtion tool
@function_tool
def add(a, b):
    return a + b
# 

result = Runner.run_sync(
    agent,
    " 2 and 2"
)

result = Runner.run_sync(
    agent,
    input= "add 2 and 2"
)
print(result.final_output)

result1 = Runner.run_sync(
    agent,
    input= "subtract 2 from 6"
)
print(result1.final_output)

result2 = Runner.run_sync(
    agent,
    input = "3*3"
)
print(result2.final_output)

result3 = Runner.run_sync(
    agent,
    input = "9/3"
)
print(result3.final_output)

result4 = Runner.run_sync(
    agent,
    input = "Who is the founder of Pakistan?"
)
print(result4.final_output)
