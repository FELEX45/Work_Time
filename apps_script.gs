/***********************************************************************
 * Табель — приёмник данных на Google Диске
 *
 * Как развернуть (5 минут, всё в вашем аккаунте):
 *  1. Откройте https://script.google.com → «Новый проект».
 *  2. Удалите заготовку и вставьте весь этот файл.
 *  3. В строке TOKEN ниже замените код доступа на свой (например: tabel-2026-x7).
 *  4. Нажмите «Развернуть» → «Новое развёртывание» → тип «Веб-приложение»:
 *       • Запуск от имени: Я
 *       • Доступ: Все, у кого есть ссылка
 *     → «Развернуть», разрешите доступ своему аккаунту.
 *  5. Скопируйте адрес вида https://script.google.com/macros/s/…/exec
 *  6. В приложении: блок «Google Диск» → вставьте адрес и код доступа → «Подключить».
 *
 * Файл tabel-backup.json появится в «Мой диск» того аккаунта, под которым
 * развёрнут скрипт. Все смены всех профилей хранятся именно там.
 ***********************************************************************/

const FILE_NAME = "tabel-backup.json";
const TOKEN = "СМЕНИТЕ-МЕНЯ-на-свой-код";   // ← код доступа, его же вводим в приложении

function doGet(e) {
  const params = (e && e.parameter) || {};
  const result = handle(params.token, null);
  const callback = params.callback;
  if (callback) {                       // ответ для случая, когда браузер режет обычный запрос
    return ContentService
      .createTextOutput(callback + "(" + JSON.stringify(result) + ");")
      .setMimeType(ContentService.MimeType.JAVASCRIPT);
  }
  return jsonOut(result);
}

function doPost(e) {
  let body = {};
  try { body = JSON.parse((e && e.postData && e.postData.contents) || "{}"); } catch (err) {}
  return jsonOut(handle(body.token, body.action === "write" ? body.payload : null));
}

function jsonOut(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function handle(token, payload) {
  if (String(token) !== String(TOKEN)) return { ok: false, error: "bad token" };
  try {
    return payload ? writeFile(payload) : readFile();
  } catch (err) {
    return { ok: false, error: String(err) };
  }
}

function findFile() {
  const files = DriveApp.getFilesByName(FILE_NAME);
  return files.hasNext() ? files.next() : null;
}

function readFile() {
  const file = findFile();
  if (!file) return { ok: true, payload: null, updatedAt: null };
  const text = file.getBlob().getDataAsString("UTF-8");
  let data = {};
  try { data = JSON.parse(text); } catch (err) {}
  return { ok: true, payload: data, updatedAt: data.updatedAt || null };
}

function writeFile(payload) {
  const text = JSON.stringify(payload);
  const file = findFile();
  if (file) file.setContent(text);
  else DriveApp.createFile(FILE_NAME, text, MimeType.PLAIN_TEXT);
  return { ok: true, savedAt: new Date().toISOString() };
}
