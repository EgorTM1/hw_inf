def to_base(x, base):
    s = []

    while x > 0:
        s.append(x % base)
        x //= base

    return list(reversed(s))

alph = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def task_1():
    for x in alph[:15]:
        a = int(f'123{x}5', 15)

        if a % 14 == 0:
            return x

def task_2():
    lst = []

    for x in alph[:15]:
        a = int(f'12{x}35', 15)

        if a % 4 == 0:
            lst.append(x)

    return sorted(lst)

def task_3():
    for x in alph[:22]:
        a = int(f'{x}23{x}5', 22)

        if a % 37 == 0:
            return x

def task_4():
    lst = []

    for x in alph[:25]:
        for y in alph[:25]:
            a = int(f'7{y}23{x}5', 25)

            if a % 131 == 0:
                lst.append(a // 131)


    return max(lst)

def task_5():
    cnt = 0

    for x in range(44):
        a = 1 * 44 ** 3 + x * 44 ** 2 + 2 * 44 ** 1 + 3 * 44 ** 0

        if a % 3 == 0:
            cnt += 1

    return cnt

def task_6():
    for x in alph[:21]:
        for y in alph[:21]:
            a = int(f'12{y}{x}9', 21) + int(f'36{y}99', 21)

            if a % 18 == 0:
                if y == '5':
                    return a // 18

def task_7():
    for x in alph[:13]:
        a = int(f'186{x}4', 13) + int(f'5{x}716', 13)

        if a % 11 == 0:
            return a // 11

def task_8():
    for A in range(1, 10000):
        for x in alph[:13]:
            for y in alph[:13]:
                M = int(f'2{y}23{x}5', 15)
                N = int(f'67{x}9{y}', 13)

                if (M + A) % N == 0:
                    return A

def task_9():
    for x in alph[:19]:
        a = int(f'55{x}36', 19) + int(f'{x}2724', 19)

        if a % 11 == 0:
            return a // 11

def task_10():
    lst = []

    for x in alph[:15]:
        a = int(f'131{x}1', 15) + int(f'13{x}3', 17)

        if a % 11 == 0:
            lst.append(a // 11)

    return lst[-1]


print('1 задание: ', task_1()) # 3
print('2 задание: ', task_2()) # 37B
print('3 задание: ', task_3()) # 12
print('4 задание: ', task_4()) # 575755
print('5 задание: ', task_5()) # 15
print('6 задание: ', task_6()) # 47594
print('7 задание: ', task_7()) # 18182
print('8 задание: ', task_8()) # 1535
print('9 задание: ', task_9()) # 135122
print('10 задание: ', task_10()) # 6101