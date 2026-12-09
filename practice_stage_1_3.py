from task_manager.model import Task
from task_manager.operations import (
    find_task,
    add_task,
    delete_task,
    get_all_tasks
)
tasks = []

task1 = Task(1, "学习泛函分析", "数学")
task2 = Task(2, "学习 Python", "应用")
task3 = Task(3, "阅读 AlphaZero", "应用")


# 测试A，添加任务
t1=add_task(tasks,task1)
if t1:
    print('添加成功')
t2=add_task(tasks,task2)
t3=add_task(tasks,task3)
# 检查列表长度是否为3
assert len(tasks)==3
#再添加一个ID为1的任务
task4=Task(1,'AI','AI')
t4=add_task(tasks,task4)
if not t4:
    print('没有添加新任务，由于ID重复')
    print(len(tasks))

# 测试任务B：查找任务

task=find_task(tasks,2)
if task==task2:
    print('查找成功')

# 查找一个不存在的Id
task=find_task(tasks,33)
if task is None:
    print('没有查到任务')

# 测试C：删除任务

# 删除ID=2的任务


if delete_task(tasks,2):
    print('删除成功')
    print(len(tasks))

if not delete_task(tasks,2):
    print('删除失败，重复删除')
    print(len(tasks))

# 测试任务D:获取任务集合

get_all_tasks(tasks)

print('与原来的列表是否是不同对象',get_all_tasks(tasks)is tasks)
print('内部Task对象是否是不同对象',get_all_tasks(tasks)[0]is tasks[0])