import sys
import importlib.util

print("解释器路径：", sys.executable)
print("Python版本：", sys.version)
print("当前环境：", sys.prefix)

for name in ["numpy", "pandas", "matplotlib", "torch", "ipykernel"]:
    spec = importlib.util.find_spec(name)
    print(name, "可找到" if spec else "未找到")