# КТ3. Требования и проект архитектуры приложения

## 1. Модули приложения

| Модуль | Назначение |
|---|---|
| ui.py | Консольное меню, ввод и отображение задач |
| tasks.py | Добавление, выполнение, удаление и поиск задач |
| storage.py | Сохранение и загрузка данных JSON |

## 2. Схема архитектуры

```mermaid
flowchart TD
    A[Пользователь] <--> B[ui.py]
    B <--> C[tasks.py]
    B <--> D[storage.py]
    D <--> E[tasks.json]
```

Каждый модуль отвечает за свою часть программы.
Модули взаимодействуют через интерфейсы функций.
Формат хранения данных скрыт в storage.py.

## 3. Интерфейсы модулей

Task — запись с полями id (int), title (str), done (bool).

| Функция | Вход | Выход |
|---|---|---|
| ui.show_tasks | tasks | Вывод списка, None |
| tasks.add_task | tasks, title: str | Новая задача Task |
| tasks.complete_task | tasks, task_id: int | bool |
| tasks.delete_task | tasks, task_id: int | bool |
| tasks.search_tasks | tasks, query: str | Список совпадений |
| storage.load_tasks | Без параметров | Список задач |
| storage.save_tasks | tasks | None |

## 4. Заготовки интерфейсов

```python
# ui.py
def show_tasks(tasks): ...

# tasks.py
def add_task(tasks, title): ...
def complete_task(tasks, task_id): ...
def delete_task(tasks, task_id): ...
def search_tasks(tasks, query): ...

# storage.py
def load_tasks(): ...
def save_tasks(tasks): ...
```

## 5. Таблица трассируемости

| US | Требование | Модуль | Функция |
|---|---|---|---|
| US-1 | Добавление задач | tasks | add_task() |
| US-2 | Просмотр списка | ui | show_tasks() |
| US-3 | Сохранение и загрузка | storage | save_tasks(), load_tasks() |
| US-4 | Отметка выполнения | tasks | complete_task() |
| US-5 | Удаление задач | tasks | delete_task() |
| US-6 | Поиск задач | tasks | search_tasks() |

Архитектура представляет проект разделения приложения на модули.
