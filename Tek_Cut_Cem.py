def cem(n):
    if n == 0:
        return 0
    else:
        return n+ cem(n-1)
netice = cem(100)
print("0-dan 100-ə qədər ədədlərin cəmi:", netice)
#0-dan 100-e qeder ededlerin cemi

def cut_cem(n):
    if n <= 0:
        return 0
    elif n % 2 == 0:
        return n + cut_cem(n - 2)
    else:
        return cut_cem(n - 1)
netice = cut_cem(100)
print("0-dan 100-ə qədər cüt ədədlərin cəmi:", netice)
# 0-dan 100-e qeder cut ededlerin cemi

def tek_cem(n):
    if n <= 0:
        return 0
    elif n % 2 != 0:
        return n + tek_cem(n - 2)
    else:
        return tek_cem(n - 1)
netice = tek_cem(100)
print("0-dan 100-ə qədər tək ədədlərin cəmi:", netice)
# 0-dan 100-e qeder tek ededlerin cemi
