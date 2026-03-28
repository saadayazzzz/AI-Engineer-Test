import os
import shutil
from pathlib import Path


env_path = Path(".env")
if not env_path.exists():
    task2_env = Path(r"g:\Job Task\Task_2.2_AI_Image_Tagging_System\.env")
    if task2_env.exists():
        shutil.copy(task2_env, env_path)

import app


print("Initializing Vector DB and Embedding PDFs...")
vectorstore = app.init_vectorstore()
rag_chain = app.get_rag_chain(vectorstore)

print("\n==================================")

q1 = "What are the primary colors for the StrideGreen brand?"
print(f"User > {q1}")
print(f"Bot  >\n{rag_chain.invoke(q1)}")
print("==================================")


q2 = "How many pre-orders did the Vanguard Campaign achieve?"
print(f"User > {q2}")
print(f"Bot  >\n{rag_chain.invoke(q2)}")
print("==================================")


q3 = "What is the capital of France?"
print(f"User > {q3}")
print(f"Bot  >\n{rag_chain.invoke(q3)}")
print("==================================")
