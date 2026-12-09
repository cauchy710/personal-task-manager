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
    get_all_tasks
)


def main():
        #导入自增id
    tasks: list[Task] = []
    next_id = 1
    while True:
        print("\n ====  个人任务管理菜单  ====")
        print(" 1.查看全部任务")
        print(" 2.添加任务")
        print('3.删除任务')
        print(' 0.退出')
        choice=input("请按需输入0-8").strip()
        if choice=="0":
            print('您已经退出菜单')
            break
        elif choice=='1':
            # 输出全部的名字
            all_taskes=get_all_tasks(tasks)
            if not all_taskes:
                print('暂无任务')
            else:
                for task in all_taskes:
                    tags_text = ", ".join(task.tags) if task.tags else "无"
                    #", ".join(task.tags) 会把标签列表拼成便于阅读的字符串
                    print(
                        f'ID:{task.id}|名称:{task.title}|'
                        f'分类:{task.category}|标签:{tags_text}|'
                    )
        elif choice=='2':
            #获取任务名称，分类和标签，创建Task
            title=input('请输入任务名称').strip()
            if not title:
                print("任务名称不能为空，请重新操作")
                continue
            category=input('请输入任务分类(数学/应用)')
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

        elif choice in ("4", "5", "6", "7", "8"):
                    print('对应功能尚未实现')
        else:
            print('当前输入无效')

