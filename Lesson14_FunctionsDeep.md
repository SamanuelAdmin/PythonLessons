# Lesson 14
## Тема: Функції. Частина 2 

### Теоретична частина:
- Позиційні та іменовані аргументи 
- Значення за замовчуванням: def f(x, n=10) *args і **kwargs 
- Lambda-функції: lambda x: x * 2 
- Функції як аргументи: sorted(list, key=...) 
- Рекурсія: функція що викликає саму себе 

### Практична частина:
- Функція stats(*numbers): словник з min, max, sum, average 
- Сортування списку словників за полем через lambda 
- Рекурсивна функція fibonacci(n) 


### NOTES
Позиційні та іменовані аргументи 

**Типи аргументів**
- позиційні аргументи (positional arguments)
- іменовані аргументи (keyword arguments)
- опціональні аргументи (default arguments)
- аргумети довільної довжини (variable-length argumens)

#### Позиційні аргументи
Позиційні аргументи — це **аргументи функції, які передаються у функцію відповідно до їхнього порядку або позиції**. 
Вони є обов'язковими, функція повина викликатися рівно з тією кількісттю аргументів, яку вона очікує отримати.
Інакше інтерпритатор викличе **TypeError**.

_Приклад виключення:_ 
```
Traceback (most recent call last):
  File "<python-input-1>", line 1, in <module>
    a(1, 2)
    ~^^^^^^
TypeError: a() missing 1 required positional argument: 'c'
```

#### Іменовані аргументи
**Передаються виключно при виклику функції**, основні задачі реалізації - **покращити читаємість коду** 
та можливість **передати аргументи без конкретної послідовності**.


#### Опціональні аргументи (аргументи з значенням за замовчуванням)
Є можливість зробити аргументи (параметри) функції необов'язковими, вказавши значення за замовчуванням.
Для цього потрібно передати це значення при ініціалізації функції.
Важливо!


#### Синтаксис:

_Positional arguments_: 

``` python
def function_name(pos_arg1, pos_arg2):
  ...
```

_Keyword arguments_:

```python
function_name(pos_arg1=value1, pos_arg2=value2)
```

_Default arguments_:

```python
def function_name(kw_arg1=value1, kw_arg2=value2):
  ...
```

**With annotations:**

```python
def function_name1(pos_arg1: DataType, pos_arg2: DataType) -> DataType:
  return DataType()

def function_name2(kw_arg1: DataType=value1, kw_arg2: DataType=value2) -> DataType:
  return DataType()
```

При викликах функцій **можна одночасно використовувати як позиційні, так і іменовані аргументи**. 
Спочатку треба вказати певну кількість позиційних аргументів, які будуть заміщати відповідні їм по порядку параметри, 
а потім для усіх аргументів, що залишились, вказуємо іменовані аргументи у довільному порядку:

```python
# For example:
def function(kwarg1=0, kwarg2=1, kwarg3=2, kwarg4=3):
  print(kwarg1, kwarg2, kwarg3, kwarg4)

function(10, 11, kwarg4=12, kwarg3=13)

# OUTPUT: 10 11 13 12
```


### CODE PART

#### First task:
- Функція stats(*numbers): словник з min, max, sum, average
[Solution with tests](https://github.com/SamanuelAdmin/PythonLessons/blob/master/code/lesson14_1.py)
How to run:
<code>python3 lesson14_1.py</code>
