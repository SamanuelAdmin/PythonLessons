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

**Важливо!**
В Python 3 є можливість явно вказати, щоб частина аргументів завжди передавалась тільки як позиційні або тільки як ключові. Узагальнено визначення функції виглядає так: 
- _Функції standard_arg можна передавати як позиційні, так і іменовані аргументи:_
```
>>> def standard_arg(arg):
...     print(arg)
>>> standard_arg(2)
2
>>> standard_arg(arg=2)
2
```

- _Функції pos_only_arg можна передавати лише позиційні аргументи:_
```
>>> def pos_only_arg(arg, /):
...     print(arg)
>>> pos_only_arg(1)
1
>>> pos_only_arg(arg=1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: pos_only_arg() got an unexpected keyword argument 'arg'
>>>
```

- _Функції kwd_only_arg можна передавати лише іменовані аргументи:_
```
>>> def kwd_only_arg(*, arg):
...     print(arg)
>>> kwd_only_arg(3)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: kwd_only_arg() takes 0 positional arguments but 1 was given
>>> kwd_only_arg(arg=3)
3
```


#### Опціональні аргументи (аргументи з значенням за замовчуванням)
Є можливість зробити аргументи (параметри) функції необов'язковими, вказавши значення за замовчуванням.
Для цього потрібно передати це значення при ініціалізації функції.
Тоді якщо не передати нове значення - аргумент набуває заданного, а якщо передати - нового.

**Важливо! Не змінні типи даних треба передавати за допомогою функцій, щоб запобігти проблемам з пам'яттю!**
(Правильний приклад: <code>def func(default_list=list()): ...</code>)

#### Аргумети довільної довжини (args, kwargs)
Використовуючи ***args** в параметрах функції ми цим самим вказуємо, що тут функція може отримати невизначену наперед кількість неіменованих аргументів. **Зірочка перед ідентифікатором означає, що це ім'я буде вказувати на кортеж**, який і буде містити усі **неіменовані аргументи, які ми передали функції**.
Для передачі **довільної кількості іменованих аргументів використовуємо синтаксис **kwargs****. У цьому випадку **kwargs — словник, що містить імена аргументів та їх значення**.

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

_Variable-length argumens_:

```python
def function_name1(*args, **kwargs):
  ...

def function_name2(pos_arg1, *args, kw_arg1, **kwargs):
  ...
```

**With annotations:**

```python
def function_name1(pos_arg1: DataType, pos_arg2: DataType) -> DataType:
  return DataType()

def function_name2(kw_arg1: DataType=value1, kw_arg2: DataType=value2) -> DataType:
  return DataType()

def function_name3(pos_arg1: DataType, *args: DataType) -> DataType:
  # NOTE! We dont need to annotate ARGS as a tuple!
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


#### Lambda фуннкції
Анонімні, або лямбда функції - це функції, які не мають ім'я, та створюються завдяки ключовому слову lambda.
Зазвичай використовуються лише раз у функціях або методах, що приймають як один з аргументів функцію.

_Синтаксис_:
```python
# creating function
lambda function_arguments: condition

# Example:
power = lambda x: x ** 2

# Example of usage
y = power(1)
new_list = list(
  map(
    [1, 2, 3, 4], power
  )
) # in this example we using lambda function for every element in the array

Equivalent of:
old_list = [1, 2, 3, 4]
def power(x): return x**2

# First version
new_list = []
for element in old_list:
  new_list.append(power(element))

# Second version
new_list = [power(i) for i in old_list]
```

### Функції як аргументи
Функцію можно також передати як аргумент, як і будь який інший об'єкт.
Для цього потрібно вказати назву функції (без дужок) як аргумент фукнції при виклику, 
або передати lambda фукнцію.
В тілі функції таку функцію можна буде використовувати через аргумент, викликавши його як звичайну функцію.
**Важливо! Такий підхід використовується в багатьох вбудованих функцій та методів Python, 
таких як sorted, filter, map і т. д.**

_Синтаксис_:
```python
def inner_function1(x):
  return x + 10

inner_function2 = lambda x: x + 11

def outer_function(y, inner):
  inner_res = inner(y)
  return inner_res * y

outer_function(11, inner_function1) 
outer_function(12, inner_function2) 
```

### Рекурсія
Рекурсія — це процес визначення чогось у межах самого себе. Прикладом у фізичному світі може бути розміщення
двох дзеркал одне напроти одного. Будь-який об’єкт між ними відображатиметься рекурсивно.
У Python ми знаємо, що функція може викликати інші функції. Функція може навіть викликати саму себе.
Подібні типи конструкцій називаються рекурсивними функціями.

_Приклад - функція вирахування факторіалу_
```python
def factorial(x):
    if x == 1:
        return 1
    else:
        return (x * factorial(x-1))
num = 3
print("The factorial of", num, "is", factorial(num))
```

**Важливо! Будь яку рекурсивну функцію можна записати без використання рекурсії!**
**Важливо х2! Будь яка рекурсія має кінцеву кількість ітерацій, після чого буде викликано виключення.**
Цк пов'язано з особливісттю обмеження стеку та стек-фреймами функцій.


### CODE PART

#### First task:
- Функція stats(*numbers): словник з min, max, sum, average<br>
[Solution with tests](https://github.com/SamanuelAdmin/PythonLessons/blob/master/code/lesson14_1.py)
- How to run:
<code>python3 lesson14_1.py</code>
