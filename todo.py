tasks = []

def view_tasks():
    for i, t in enumerate(tasks, 1):
        print(f'{i}. {t}')
