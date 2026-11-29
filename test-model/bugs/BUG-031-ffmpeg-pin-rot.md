# BUG-031 — ffmpeg-пины: апстрим BtbN удалил датированный autobuild-2026-10-19

**Симптом:** e2e CI всех PR красный на сборке video-образа: `docker build`
ломается на слое ffmpeg — primary-URL
`.../autobuild-2026-10-19-13-06/ffmpeg-n8.1.3-18-...tar.xz` отвечает 404,
fallback `johnvansickle.com/.../ffmpeg-7.0.2-amd64-static.tar.xz` тоже 404
(исчерпаны все ретраи install_ffmpeg.py + shell-цикл, fail fast).

**Корень:** ротация апстрима — BtbN/FFmpeg-Builds удалил датированный
релиз autobuild-2026-10-19-13-06 (ассеты «иммутабельных» датированных
релизов оказались НЕ иммутабельными — GitHub-релиз снесен целиком);
параллельно johnvansickle убрал файл 7.0.2 с прежнего URL, так что оба
источника пинов мертвы одновременно.

**Фикс:** перепин на свежий датированный релиз BtbN
autobuild-2026-11-29-12-41 (`ffmpeg-N-129398-gbfce5ca571-linux64-gpl.tar.xz`,
sha256 снят с файла вручную при скачивании). Fallback переключен с
мертвого johnvansickle на latest-ассет BtbN
(`ffmpeg-n8.1-latest-linux64-gpl-8.1.tar.xz`; пины latest дрейфуют —
осознанный компромисс: fallback живой всегда, checksum фиксирует
содержимое на момент смены пинов). Пины синхронизированы в
services/video/Dockerfile и deploy/RUNBOOK.md.

**Диагностика:** CI e2e PR #315 (и прочих открытых PR): 404 в логе сборки
video-образа; локальный `curl -fI <URL>` → HTTP/2 404 на оба старых URL.
Структура нового тарбола проверена tarfile-ом (bin/ffmpeg внутри),
sha256 сверены.

**Статус:** CLOSED hotfix-коммитом [BUG-031] в feat/openspec-210-archive
(блокер PR #315). Дата решения: 2026-11-22 (обновление пинов).
