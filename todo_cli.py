import json
from pathlib import Path
from imaplib import Continuation

TODO_FILE = Path("todos.json")

def load_todos(path: Path = TODO_FILE) -> list[dict]:
    """从JSON文件读取待办列表；首次运行或文件损坏时安全返回空列表。"""
    if not path.exists():
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except(json.JSONDecodeError, OSError) as exc:
        print(f"读取{path}失败{exc}，将使用空列表启动。")
        return []

def save_todos(todos: list[dict], path: Path = TODO_FILE) -> None:
    """将待办列表写回JSON文件，保留中文可读性。"""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)

def list_todos(todos: list[dict]) -> None:
    """打印所有待办事项。"""
    if not todos:
        print("当前还没有待办事项。")
        return

    print("\n---待办清单---")
    for item in todos:
        status = "x" if item.get("done") else " "
        print(f"[{status}] #{item['id']} {item['title']}")
    print("---------------\n")

def add_todo(todos: list[dict], title: str) -> None:
    """添加一条新代办。"""
    cleaned = title.strip()
    if not cleaned:
        print("标题不能为空，未添加。")
        return

    next_id = max((item["id"] for item in todos), default = 0) + 1
    todos.append({"id": next_id, "title": cleaned, "done": False})
    print(f"已添加：#{next_id} {cleaned}")

def mark_done(todos: list[dict], todo_id: int) -> None:
    """按 ID 标记待办为已完成。"""
    for item in todos:
        if item["id"] == todo_id:
            item["done"] = True
            print(f"已完成：#{todo_id} {item['title']}")
            return
    print(f"未找到ID为{todo_id}的代办。")

def main() -> None:
    todos = load_todos()

    while True:
        print("1. 查看待办  2. 添加待办  3. 标记完成  0. 保存并退出")
        choice = input("请选择操作：").strip()

        if choice == "1":
            list_todos(todos)
        elif choice == "2":
            title = input("请输入待办标题：")
            add_todo(todos, title)
        elif choice == "3":
            raw_id = input("请输入要完成的任务ID：").strip()
            try:
                todo_id = int(raw_id)
            except ValueError:
                print("输入无效，请输入数字ID（例如1）。")
                continue
            mark_done(todos, todo_id)
        elif choice == "0":
            save_todos(todos)
            print(f"已保存到{TODO_FILE}，再见！")
            break
        else:
            print("无效选项，请输入0， 1， 2或3。")

if __name__ == "__main__":
    main()
