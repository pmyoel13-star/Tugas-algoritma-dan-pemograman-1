def faktorial(n):
    """menghitung faktorial dari angka n."""
    if n == 0 :
        return 1
    else:
        return n * faktorial(n-1)
print(faktorial(11))