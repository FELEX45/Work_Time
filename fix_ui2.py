import io, re
p = r"C:\Users\Professional\Desktop\DeepSeek\work_time_repo\index.html"
t = io.open(p, encoding="utf-8").read()

# 1) убрать окно настроек Google
i = t.index("<!-- Окно настроек общего хранилища -->")
j = t.index("<script>", i)
removed = t[i:j]
t = t[:i] + t[j:]
print("удалён блок настроек, символов:", len(removed))

# 2) заменить карточку «Google Диск» на тонкую строку-индикатор
start = t.index('<div class="card backup">\n  <div class="backup-head"><b>Google Диск</b>')
end = t.index('<div class="card backup">\n  <div class="backup-head"><b>Копия файлом</b>')
line = ('<div class="sync-line hide" id="syncLine">\n'
        '  <span class="sync-dot" id="syncDot"></span>\n'
        '  <span id="syncText">Синхронизация</span>\n'
        '</div>\n\n')
t = t[:start] + line + t[end:]
print("карточка заменена на строку-индикатор")

# 3) стили
css_old = """.sync-btn{display:flex;align-items:center;gap:12px;width:100%;text-align:left;padding:13px;border-radius:16px;
  background:var(--card-soft);border:1px solid var(--border)}
.sync-ico{width:42px;height:42px;border-radius:13px;background:rgba(10,132,255,.16);color:var(--blue);
  display:flex;align-items:center;justify-content:center;font-size:21px;flex:0 0 auto}
.sync-btn.ok .sync-ico{background:rgba(48,209,88,.16);color:var(--green)}
.sync-btn.busy .sync-ico{animation:pulsing 1s ease-in-out infinite}
@keyframes pulsing{50%{opacity:.35}}
.sync-text{flex:1;min-width:0;display:block}
.sync-text b{display:block;font-size:15px}
.sync-text small{display:block;color:var(--muted);font-size:12px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sync-arrow{color:var(--muted);font-size:22px;flex:0 0 auto}
#syncStatus{cursor:pointer;text-decoration:underline dotted;text-underline-offset:3px}
.drive-note{color:var(--muted);font-size:13px;line-height:1.45;margin:0 0 14px}"""

css_new = """.sync-line{display:flex;align-items:center;justify-content:center;gap:8px;margin:12px 0 0;
  font-size:12px;color:var(--muted);cursor:pointer}
.sync-dot{width:8px;height:8px;border-radius:50%;background:var(--muted);flex:0 0 auto}
.sync-dot.ok{background:var(--green);box-shadow:0 0 8px rgba(48,209,88,.55)}
.sync-dot.busy{background:var(--orange);animation:pulsing 1s ease-in-out infinite}
.sync-dot.bad{background:var(--red)}
@keyframes pulsing{50%{opacity:.35}}"""

assert css_old in t, "старые стили не найдены"
t = t.replace(css_old, css_new)
io.open(p, "w", encoding="utf-8", newline="\n").write(t)
print("стили обновлены")
for name in ("syncButton", "syncStatus", "syncTitle", "syncSubtitle", "driveOverlay", "driveClientIdInput", "driveSaveButton"):
    print(f"  {name}: {t.count(name)}")
