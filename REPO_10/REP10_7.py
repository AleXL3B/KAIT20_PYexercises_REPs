def custom_filter(lt):
    t = 0
    for i in lt:
        if isinstance(i, int):
            if i % 7 == 0:
                t += i

    print(f"сумма: {t}")

    if t > 83:
        return False
    else:
        return True


ui = input()
ilist = eval(f"[{ui}]")
print(custom_filter(ilist))