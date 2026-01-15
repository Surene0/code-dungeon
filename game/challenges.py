"""
Задачи для игры
"""

class Challenge:
    def __init__(self, id, name, description, template, tests, hints=None):
        self.id = id
        self.name = name
        self.description = description
        self.template = template
        self.tests = tests
        self.hints = hints or []
    
    def check_solution(self, user_code):
        """Проверяет решение пользователя"""
        results = []
        
        try:
            namespace = {}
            exec(user_code, namespace)
            
            func_name = self.template.split('(')[0].split()[-1]
            
            for test_input, expected in self.tests:
                if func_name in namespace:
                    func = namespace[func_name]
                    result = func(test_input)
                    success = result == expected
                    results.append({
                        'input': test_input,
                        'expected': expected,
                        'result': result,
                        'success': success
                    })
                else:
                    results.append({
                        'input': test_input,
                        'expected': expected,
                        'result': 'Функция не найдена',
                        'success': False
                    })
        except Exception as e:
            for test_input, expected in self.tests:
                results.append({
                    'input': test_input,
                    'expected': expected,
                    'result': f'Ошибка: {type(e).__name__}',
                    'success': False
                })
        
        return results
    
    def get_all_passed(self, results):
        return all(r['success'] for r in results) if results else False


# Все задачи (21 задача)
ALL_CHALLENGES = [
    Challenge(
        id=1,
        name="Переверни строку",
        description="Напишите функцию reverse_string(text),\nкоторая возвращает перевернутую строку.\n\nПример:\nreverse_string('hello') -> 'olleh'",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def reverse_string(text):
    # Ваш код здесь
    pass""",
        tests=[
            ("hello", "olleh"),
            ("Python", "nohtyP"),
            ("123", "321"),
            ("", "")
        ],
        hints=[
            "Используйте срез строки: text[::-1]",
            "Или цикл: for char in text:",
            "Не забудьте return"
        ]
    ),
    
    Challenge(
        id=2,
        name="Сумма чисел",
        description="Напишите функцию sum_numbers(n),\nкоторая возвращает сумму чисел от 1 до n.\n\nПример:\nsum_numbers(5) -> 15",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def sum_numbers(n):
    # Ваш код здесь
    pass""",
        tests=[
            (5, 15),
            (10, 55),
            (1, 1),
            (0, 0)
        ],
        hints=[
            "Используйте цикл for и range(n+1)",
            "Или формулу: n*(n+1)//2"
        ]
    ),
    
    Challenge(
        id=3,
        name="Палиндром",
        description="Напишите функцию is_palindrome(text),\nкоторая проверяет, является ли строка палиндромом.\n\nПример:\nis_palindrome('racecar') -> True",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def is_palindrome(text):
    # Ваш код здесь
    pass""",
        tests=[
            ("racecar", True),
            ("hello", False),
            ("a", True),
            ("madam", True)
        ],
        hints=[
            "Сравните строку с её перевернутой версией",
            "text == text[::-1]"
        ]
    ),
    
    Challenge(
        id=4,
        name="Четные числа",
        description="Напишите функцию filter_even(numbers),\nкоторая возвращает список четных чисел.\n\nПример:\nfilter_even([1, 2, 3, 4, 5]) -> [2, 4]",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def filter_even(numbers):
    # Ваш код здесь
    pass""",
        tests=[
            ([1, 2, 3, 4, 5], [2, 4]),
            ([2, 4, 6, 8], [2, 4, 6, 8]),
            ([1, 3, 5], []),
            ([], [])
        ],
        hints=[
            "Используйте for num in numbers:",
            "Проверяйте num % 2 == 0",
            "Используйте result.append(num)"
        ]
    ),
    
    Challenge(
        id=5,
        name="Максимум",
        description="Напишите функцию find_max(numbers),\nкоторая возвращает максимальное число в списке.\n\nПример:\nfind_max([3, 7, 2, 9, 1]) -> 9",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def find_max(numbers):
    # Ваш код здесь
    pass""",
        tests=[
            ([3, 7, 2, 9, 1], 9),
            ([5, 5, 5], 5),
            ([10], 10),
            ([-1, -5, -3], -1)
        ],
        hints=[
            "Используйте переменную для хранения максимума",
            "Инициализируйте её первым элементом списка",
            "Или используйте встроенную функцию max()"
        ]
    ),
    
    Challenge(
        id=6,
        name="Факториал",
        description="Напишите функцию factorial(n),\nкоторая возвращает факториал числа n.\n\nПример:\nfactorial(5) -> 120",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def factorial(n):
    # Ваш код здесь
    pass""",
        tests=[
            (5, 120),
            (3, 6),
            (1, 1),
            (0, 1)
        ],
        hints=[
            "Факториал 0 равен 1",
            "Используйте цикл или рекурсию",
            "n! = 1 * 2 * 3 * ... * n"
        ]
    ),
    
    Challenge(
        id=7,
        name="Счетчик букв",
        description="Напишите функцию count_vowels(text),\nкоторая считает количество гласных букв (a,e,i,o,u).\n\nПример:\ncount_vowels('hello') -> 2",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def count_vowels(text):
    # Ваш код здесь
    pass""",
        tests=[
            ("hello", 2),
            ("python", 1),
            ("aeiou", 5),
            ("xyz", 0)
        ],
        hints=[
            "Гласные: 'aeiou'",
            "Используйте text.lower()",
            "Проверяйте if char in 'aeiou'"
        ]
    ),
    
    Challenge(
        id=8,
        name="Уникальные элементы",
        description="Напишите функцию unique_elements(lst),\nкоторая возвращает список уникальных элементов.\n\nПример:\nunique_elements([1,2,2,3,3,3]) -> [1,2,3]",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def unique_elements(lst):
    # Ваш код здесь
    pass""",
        tests=[
            ([1,2,2,3,3,3], [1,2,3]),
            ([5,5,5], [5]),
            ([1,2,3], [1,2,3]),
            ([], [])
        ],
        hints=[
            "Используйте пустой список для результата",
            "Проверяйте if item not in result:",
            "Или используйте list(set(lst))"
        ]
    ),
    
    Challenge(
        id=9,
        name="Среднее значение",
        description="Напишите функцию average(numbers),\nкоторая возвращает среднее значение чисел.\n\nПример:\naverage([1,2,3,4,5]) -> 3.0",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def average(numbers):
    # Ваш код здесь
    pass""",
        tests=[
            ([1,2,3,4,5], 3.0),
            ([10,20,30], 20.0),
            ([5], 5.0),
            ([], 0.0)
        ],
        hints=[
            "Сумма всех чисел / количество",
            "Используйте sum(numbers) и len(numbers)",
            "Проверьте пустой список"
        ]
    ),
    
    Challenge(
        id=10,
        name="Калькулятор",
        description="Напишите функцию calculate(a,b,operation),\nкоторая выполняет операцию +,-,*,/.\n\nПример:\ncalculate(10,5,'+') -> 15",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def calculate(a, b, operation):
    # Ваш код здесь
    pass""",
        tests=[
            ((10,5,'+'), 15),
            ((10,5,'-'), 5),
            ((10,5,'*'), 50),
            ((10,5,'/'), 2.0)
        ],
        hints=[
            "Используйте if-elif для операций",
            "Для деления проверьте b != 0",
            "Возвращайте результат операции"
        ]
    ),
    
    Challenge(
        id=11,
        name="Минимальное значение",
        description="Напишите функцию find_min(numbers),\nкоторая возвращает минимальное число в списке.\n\nПример:\nfind_min([3,7,2,9,1]) -> 1",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def find_min(numbers):
    # Ваш код здесь
    pass""",
        tests=[
            ([3,7,2,9,1], 1),
            ([5,5,5], 5),
            ([10], 10),
            ([-1,-5,-3], -5)
        ],
        hints=[
            "Используйте переменную для хранения минимума",
            "Инициализируйте её первым элементом",
            "Или используйте встроенную функцию min()"
        ]
    ),
    
    Challenge(
        id=12,
        name="Квадраты чисел",
        description="Напишите функцию squares(n),\nкоторая возвращает список квадратов чисел от 1 до n.\n\nПример:\nsquares(5) -> [1,4,9,16,25]",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def squares(n):
    # Ваш код здесь
    pass""",
        tests=[
            (5, [1,4,9,16,25]),
            (3, [1,4,9]),
            (1, [1]),
            (0, [])
        ],
        hints=[
            "Используйте range(1, n+1)",
            "Квадрат: i * i или i**2",
            "Добавляйте в список result.append(i*i)"
        ]
    ),
    
    Challenge(
        id=13,
        name="Фибоначчи",
        description="Напишите функцию fibonacci(n),\nкоторая возвращает n-е число Фибоначчи.\n\nПример:\nfibonacci(7) -> 13",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def fibonacci(n):
    # Ваш код здесь
    pass""",
        tests=[
            (7, 13),
            (5, 5),
            (1, 1),
            (0, 0)
        ],
        hints=[
            "F(0)=0, F(1)=1",
            "F(n)=F(n-1)+F(n-2)",
            "Используйте цикл или рекурсию"
        ]
    ),
    
    Challenge(
        id=14,
        name="Анаграмма",
        description="Напишите функцию is_anagram(a,b),\nкоторая проверяет, являются ли строки анаграммами.\n\nПример:\nis_anagram('listen','silent') -> True",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def is_anagram(a, b):
    # Ваш код здесь
    pass""",
        tests=[
            (("listen","silent"), True),
            (("hello","world"), False),
            (("python","typhon"), True),
            (("a","a"), True)
        ],
        hints=[
            "Анаграммы имеют одинаковые буквы",
            "Используйте sorted(a) == sorted(b)",
            "Уберите пробелы и приведите к нижнему регистру"
        ]
    ),
    
    Challenge(
        id=15,
        name="Простое число",
        description="Напишите функцию is_prime(n),\nкоторая проверяет, является ли число простым.\n\nПример:\nis_prime(17) -> True",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def is_prime(n):
    # Ваш код здесь
    pass""",
        tests=[
            (17, True),
            (4, False),
            (2, True),
            (1, False)
        ],
        hints=[
            "Простое число делится только на 1 и себя",
            "Проверяйте делители от 2 до sqrt(n)",
            "Числа <=1 не простые"
        ]
    ),
    
    Challenge(
        id=16,
        name="Сумма цифр",
        description="Напишите функцию digit_sum(n),\nкоторая возвращает сумму цифр числа.\n\nПример:\ndigit_sum(123) -> 6",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def digit_sum(n):
    # Ваш код здесь
    pass""",
        tests=[
            (123, 6),
            (999, 27),
            (0, 0),
            (1000, 1)
        ],
        hints=[
            "Преобразуйте число в строку",
            "Или используйте while n > 0:",
            "Суммируйте цифры: n % 10"
        ]
    ),
    
    Challenge(
        id=17,
        name="Реверс списка",
        description="Напишите функцию reverse_list(lst),\nкоторая возвращает перевернутый список.\n\nПример:\nreverse_list([1,2,3,4]) -> [4,3,2,1]",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def reverse_list(lst):
    # Ваш код здесь
    pass""",
        tests=[
            ([1,2,3,4], [4,3,2,1]),
            ([5,5,5], [5,5,5]),
            ([1], [1]),
            ([], [])
        ],
        hints=[
            "Используйте срез списка: lst[::-1]",
            "Или цикл в обратном порядке",
            "Или метод reversed()"
        ]
    ),
    
    Challenge(
        id=18,
        name="Капитализация",
        description="Напишите функцию capitalize_words(text),\nкоторая делает заглавной первую букву каждого слова.\n\nПример:\ncapitalize_words('hello world') -> 'Hello World'",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def capitalize_words(text):
    # Ваш код здесь
    pass""",
        tests=[
            ("hello world", "Hello World"),
            ("python programming", "Python Programming"),
            ("a b c", "A B C"),
            ("", "")
        ],
        hints=[
            "Используйте text.split()",
            "word.capitalize() делает первую букву заглавной",
            "Соедините обратно через пробел"
        ]
    ),
    
    Challenge(
        id=19,
        name="Проверка подстроки",
        description="Напишите функцию contains(sub,text),\nкоторая проверяет, содержится ли подстрока в строке.\n\nПример:\ncontains('hello','hello world') -> True",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def contains(sub, text):
    # Ваш код здесь
    pass""",
        tests=[
            (("hello","hello world"), True),
            (("python","hello world"), False),
            (("","test"), True),
            (("test",""), False)
        ],
        hints=[
            "Используйте оператор in",
            "Или метод text.find(sub) != -1",
            "Учтите пустые строки"
        ]
    ),
    
    Challenge(
        id=20,
        name="Сортировка",
        description="Напишите функцию sort_numbers(numbers),\nкоторая возвращает отсортированный список чисел.\n\nПример:\nsort_numbers([3,1,4,2]) -> [1,2,3,4]",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def sort_numbers(numbers):
    # Ваш код здесь
    pass""",
        tests=[
            ([3,1,4,2], [1,2,3,4]),
            ([5,5,3], [3,5,5]),
            ([10], [10]),
            ([], [])
        ],
        hints=[
            "Используйте встроенную sorted(numbers)",
            "Или реализуйте пузырьковую сортировку",
            "Возвращайте новый список"
        ]
    ),
    
    Challenge(
        id=21,
        name="Слияние списков",
        description="Напишите функцию merge_lists(a,b),\nкоторая объединяет два списка в один.\n\nПример:\nmerge_lists([1,2],[3,4]) -> [1,2,3,4]",  # ← ЗДЕСЬ ИСПРАВЛЕНО
        template="""def merge_lists(a, b):
    # Ваш код здесь
    pass""",
        tests=[
            (([1,2],[3,4]), [1,2,3,4]),
            (([],[1,2]), [1,2]),
            (([1,2,3],[]), [1,2,3]),
            (([],[]), [])
        ],
        hints=[
            "Используйте оператор +: a + b",
            "Или метод a.extend(b)",
            "Создайте новый список"
        ]
    )
]

def get_challenge_by_id(challenge_id):
    for challenge in ALL_CHALLENGES:
        if challenge.id == challenge_id:
            return challenge
    return None

def get_total_challenges():
    return len(ALL_CHALLENGES)