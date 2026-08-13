from agent.agent import Agent

agent = Agent()

result = agent.run(
    "test", "先计算 100 + 200，然后把结果乘以 3，再把结果减去 50"
)

print("最终回答：")
print(result)
