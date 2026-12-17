from lab_python_oop import Schoolchild, Student, Employee

try:
    from colorama import Fore, Style, just_fix_windows_console
except ImportError:
    Fore = Style = None


def main():
    if Fore is not None:
        just_fix_windows_console()
    else:
        print('colorama не установлена: вывод без цвета. Для сдачи установите пакет.')
    people = {
        '1': Schoolchild('Иванов Иван Иванович', 15, 'м', 1500, 2000),
        '2': Student('Петрова Анна Олеговна', 19, 'ж', 10000, 4000, 12000),
        '3': Employee('Сидоров Олег Петрович', 35, 'м', 35000, 70000, 3000),
    }
    while True:
        print('\n1 — Школьник\n2 — Студент\n3 — Работающий\n0 — Выход')
        try:
            choice = input('Выберите тип: ').strip()
        except (EOFError, KeyboardInterrupt):
            break
        if choice == '0':
            break
        if choice not in people:
            print('Неверный выбор')
            continue
        person = people[choice]
        if Fore is not None:
            print(Fore.CYAN + type(person).__name__ + Style.RESET_ALL)
        print(person)
        print(f'Средний доход: {person.average_income():.2f} руб./мес.')
        print(f'Средний расход: {person.average_expense():.2f} руб./мес.')

if __name__ == '__main__':
    main()
