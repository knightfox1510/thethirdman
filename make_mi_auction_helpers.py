"""Number-to-words helpers shared by the auction-preview generators."""
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
def dec(x, places=2):
    i, f = f"{x:.{places}f}".split("."); f = f.rstrip("0"); return w(int(i)) + (" point " + " ".join(ONES[int(d)] for d in f) if f else "")
def hund(n):   # 148 -> "one forty-eight", 193 -> "one ninety-three", 211 -> "two eleven"
    n = int(round(n)); return f"{w(n // 100)} {w(n % 100)}" if n % 100 >= 10 else f"{w(n // 100)} oh {w(n % 100)}"

