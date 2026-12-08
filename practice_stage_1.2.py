from task_manager.model import Task

# 1. 创建任务对象
task1 = Task(
    1,
    "学习泛函分析",
    "数学",
    ["课程", "数学"]
)

task2 = Task(
    2,
    "学习 Python",
    "应用",
    ["Python", "实习"]
)

task3 = Task(
    3,
    "阅读 AlphaZero",
    "应用",
    ["强化学习", "论文"]
)

# 2. 建立任务集合
tasks: list[Task] = [task1, task2, task3]

# 3. 展示任务
print("当前任务数量：", len(tasks))

for index, task in enumerate(tasks, start=1):
    print(
        f"{index}. [{task.category}] "
        f"{task.title} | ID={task.id} | 标签={task.tags}"
    )

# 4. 调整任务顺序
tasks[0], tasks[2] = tasks[2], tasks[0]

print("\n调整顺序后：")

for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task.title}")

# 5. 验证对象引用
selected = tasks[0]

print("\n是否引用同一个对象：", selected is task3)

selected.title = "阅读 AlphaZero 论文（精读）"

print("原始对象名称：", task3.title)

# 6. 验证浅拷贝
tasks_backup = tasks.copy()

tasks_backup[0].title = "浅拷贝测试"

print("原列表中的名称：", tasks[0].title)