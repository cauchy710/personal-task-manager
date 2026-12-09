from .model import Task
# 对任务集合进行操作，添加任务，查看任务，删除任务

# Pycharm 的补全能力太强了

#1.根据id 查找任务
def find_task(tasks:list[Task],task_id:int) -> Task|None:
    for t in tasks:
        if t.id == task_id:
            return t
    return None

#保证id的唯一性，所以需要find_task 去检测id
#id 是添加的任务自身带的
def add_task(tasks:list[Task],task:Task)->bool:
    if find_task(tasks,task.id) is None:
        #此前没有相同的id，可以添加
        tasks.append(task)
        return True
    return False

    #返回True是为了让用户知道是否添加成功，是一种函数工程手段
def delete_task(tasks:list[Task],task_id:int)->bool:
    if find_task(tasks,task_id):
        tasks.remove(find_task(tasks,task_id))
        return True
    return False

def get_all_tasks(tasks:list[Task])->list[Task]:
    return tasks.copy()
#我们希望 CLI 可以读取任务集合，但不希望调用者通过返回结果直接增删原始任务列表。

# 1.4加入  更改优先级函数
def move_task(
        tasks:list[Task],
        task_id:int,
        direction:int
) ->bool:
    if direction not in [-1,1]:
        return False
    task = find_task(tasks, task_id)
    if task is None:
        return False
    else:
        idx = tasks.index(task)
    #获取id对应的位置索引
        idj=idx+direction
        if idj < 0 or idj >= len(tasks):# 不合法动作
            return False
        else:
            tasks[idx],tasks[idj] = tasks[idj],tasks[idx]
            return True


# 1.5加入 开发任务实现分类筛选
def filter_by_category(
        tasks:list[Task],
        category:str
) -> list[Task]:
    return [task for task in tasks if task.category == category]
# 这样允许返回空列表
