import io
p = r"C:\Users\Professional\Desktop\DeepSeek\work_time_repo\index.html"
t = io.open(p, encoding="utf-8").read()

signature = 'function renderSyncLine(mode) {\n  const status = document.getElementById("syncStatus");'
i = t.index(signature)
# ищем закрывающую скобку функции
depth = 0
j = i
while j < len(t):
    ch = t[j]
    if ch == "{":
        depth += 1
    elif ch == "}":
        depth -= 1
        if depth == 0:
            j += 1
            break
    j += 1
old = t[i:j]
print("удаляю дубликат функции, символов:", len(old))
print("--- начало удаляемого ---")
print(old[:120])
t = t[:i] + t[j:].lstrip("\n")
io.open(p, "w", encoding="utf-8", newline="\n").write(t)

for name in ("syncStatus", "syncTitle", "syncSubtitle", "syncButton", "renderSyncLine"):
    print(f"  {name}: {t.count(name)}")
