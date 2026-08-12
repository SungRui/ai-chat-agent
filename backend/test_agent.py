from agent.agent import Agent

# 创建 Agent
agent = Agent()


# ===============================
# 第一次对话
# ===============================

result = agent.run("test", "计算123*456")

print("第一次回答：")
print(result)


# ===============================
# 第二次对话
# ===============================

result = agent.run("test", "把刚才的结果乘2")

print("\n第二次回答：")
print(result)
