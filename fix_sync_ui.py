import io
p = r"C:\Users\Professional\Desktop\DeepSeek\work_time_repo\index.html"
t = io.open(p, encoding="utf-8").read()

start = t.index("/* Настройки хранилища */")
end = t.index("/* ===================== Запуск ===================== */")

new = '''/* Индикатор синхронизации — одна строка, никаких настроек в интерфейсе */
function renderSyncLine(mode) {
  const line = document.getElementById("syncLine");
  const text = document.getElementById("syncText");
  const dot = document.getElementById("syncDot");
  if (!line || !text || !dot) return;
  dot.className = "sync-dot";
  if (!syncConfigured()) { line.classList.add("hide"); return; }
  line.classList.remove("hide");
  if (mode === "busy" || syncBusy) { dot.classList.add("busy"); text.textContent = "Синхронизация…"; return; }
  if (syncError) { dot.classList.add("bad"); text.textContent = "Синхронизация: ошибка — нажмите, чтобы повторить"; return; }
  dot.classList.add("ok");
  text.textContent = "Синхронизация активна" +
    (lastSyncAt ? " · " + new Date(lastSyncAt).toLocaleTimeString("ru-RU", { hour: "2-digit", minute: "2-digit" }) : "");
}

const syncLine = document.getElementById("syncLine");
if (syncLine) syncLine.addEventListener("click", () => { if (syncConfigured()) syncNow(); });

'''

t = t[:start] + new + t[end:]
t = t.replace("renderSyncCard(", "renderSyncLine(")
io.open(p, "w", encoding="utf-8", newline="\n").write(t)
print("готово; renderSyncCard осталось:", t.count("renderSyncCard"))
print("openDriveSettings осталось:", t.count("openDriveSettings"))
print("driveOverlay в скрипте:", t.count("driveOverlay"))
