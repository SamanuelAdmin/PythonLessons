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



#### Запис:

~Positional arguments~: 

``` python
def function_name(pos_arg1, pos_arg2):
  ...
```

~Keyword arguments~:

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



### CODE PART


