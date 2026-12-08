# Task数据类型
from dataclasses import dataclass,field

@dataclass
class Task:
    id: int
    title: str
    category: str
    tags: list[str]=field(default_factory=list)
    #每次调用都创建一个空列表
