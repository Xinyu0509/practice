def calculate(a,b):
    return a+b,a-b,a*b,a/b

result = calculate(10,5)
print(f"和：{result[0]},差：{result[1]},积{result[2]},商{result[3]}")