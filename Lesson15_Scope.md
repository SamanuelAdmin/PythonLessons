## Тема: Область видимості. Модулі. Початок Тетрісу 

### Теоретична частина:
- Локальна та глобальна область видимості (LEGB)
- Ключове слово global import, from ... import, as 
- Корисні модулі: math, random, os, datetime, time 
- Структура консольного Тетрісу: поле як список списків, тетроміно, кроки падіння 

### Практична частина:
- Демонстрація math, datetime 
- Старт Тетрісу: create_board(), print_board(), опис структури фігур 

### Scope Resolution in Python | LEGB Rule
Scope resolution in Python determines how variable names are searched and resolved during program execution. 
Python follows the LEGB rule, which searches for names in the 
- Local, 
- Enclosed,
- Global
- Built-in s
scopes in that order.
Understanding this rule helps avoid naming conflicts and makes it easier to work with functions,
nested functions, and global variables.

## Namespaces
A namespace is a container that maps names (identifiers) to Python objects such as variables, 
functions, classes, and modules. It helps organize names and prevents conflicts by allowing the same 
identifier to exist in different parts of a program without interfering with one another. 
Python automatically creates namespaces for modules, functions, classes, and built-in names.

```python3
x = 10
def display():
    x = 20
    print("Inside function:", x)


display()
print("Outside function:", x)
```
