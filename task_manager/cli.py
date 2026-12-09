# 编写一个函数实现以下内容
# - 显示菜单
# - 获取用户输入
# - 输入0时推出程序
# - 输入1-8时提示对应的功能尚未实现
# - 输入其他内容时，提示无效选项
# - 除了退出操作其他情况都返回菜单
from .model import Task
from .operations import (
    add_task,
    delete_task,
    get_all_tasks,
    move_task,
    filter_by_category
)

# 1.5节新增，为了方便分类展示代码

def display_tasks(tasks: list[Task])->None:
    if not tasks :
        print('暂无任务')
    else:
        for task in tasks:
            tags_text = ", ".join(task.tags) if task.tags else "无"
            print(
                f'ID:{task.id}|名称:{task.title}|'
                f'分类:{task.category}|标签:{tags_text}|'
            )
        print('\n 当前任务总展示')
        for index, task in enumerate(tasks,start=1):
            print(index,task.title)


def main():
        #导入自增id
    tasks: list[Task] = []
    next_id = 1
    while True:
        print("==== 个人任务管理器 ====")
        print()
        print(" 1. 查看全部任务")
        print(" 2. 添加任务")
        print(" 3. 删除任务")
        print(" 4. 调整任务优先级")
        print(" 5. 按分类查看任务")
        print()
        print(" 0. 退出")
        print()
        print("========================")
        choice = input("请选择操作：").strip()
        if choice=="0":
            print('您已经退出菜单')
            break
        elif choice=='1':
            # 输出全部的名字
            display_tasks(get_all_tasks(tasks))
        elif choice=='2':
            #获取任务名称，分类和标签，创建Task
            title=input('请输入任务名称').strip()
            if not title:
                print("任务名称不能为空，请重新操作")
                continue
            category = input('请输入任务分类(数学/应用)').strip()
            if category not in ('数学','应用'):
                print('分类只能是数学或者应用,请重新操作')
                continue

            tags_input = input('请输入标签，用英文逗号分隔（可以为空）')
            tags = [
                tag.strip()
                for tag in tags_input.split(",")
                if tag.strip()
            ]
            # 按照‘,’来划分
            task=Task(next_id,title,category,tags)
            if add_task(tasks,task):
                print('添加成功')
                next_id+=1
            else:
                print('添加失败，任务id已经存在')
            #id 自增加怎么会存在呢
        # 任务3
        elif choice == "3":
            task_id_input = input("请输入要删除的任务 ID：").strip()

            try:
                task_id = int(task_id_input)
            except ValueError:
                print("任务 ID 必须是整数，请重新操作")
                continue

            if delete_task(tasks, task_id):
                print("删除成功")
            else:
                print("未找到该 ID 对应的任务")
        # 任务4  调整任务优先级
        elif choice == "4":
            task_id_input = input("请输入需要移动的任务 ID：").strip()

            try:
                task_id = int(task_id_input)
            except ValueError:
                print("任务 ID 必须是整数，请重新操作")
                continue
            direction=input('如果需要上移选择1 \n 如果需要下移选择2').strip()

            if direction not in ['1','2']:
                print("请选择1或者2，请重新操作")
                continue
            # 这里千万不要搞反了，idx越小优先级越高
            if direction == '1':
                direction=-1
            else:
                direction=1
            success=move_task(tasks,task_id,direction)
            if success:
                print('任务移动成功')
            else:
                print('移动失败：任务不存在，或已经到达移动方向的边界')

        # 1.5节新增，任务展示
        elif choice == "5":
            category=input('请输入分类（数学/应用）').strip()
            if category not in ('数学','应用'):
                print('分类只能是数学或者应用,请重新操作')
                continue
            else:
                filtered_tasks = filter_by_category(tasks, category)
                display_tasks(filtered_tasks)
        else:
            print('当前输入无效')

