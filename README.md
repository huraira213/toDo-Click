## Usage

**Add some todos first**
```
python todo.py add-todo -n "Learn Click" -d "Master Click library" h
python todo.py add-todo -n "Buy milk" -d "From grocery store" m
python todo.py add-todo -n "Exercise" -d "30 minutes workout" l
```
**List all todos**
```
python todo.py list-todo
```
**List only high priority todos**
```
python todo.py list-todo h
```
**Delete a todo by index (check index from list-todo first)**
```
python todo.py del-todo 0
```
**Use with custom file**
```
python todo.py add-todo -n "Test" -d "Custom file" m custom_todos.txt
python todo.py list-todo custom_todos.txt
python todo.py del-todo 0 custom_todos.txt
```