# CYDAlbumPlayer

**Категория** — Аудио

**Автор** — неизвестен. Возможный источник — [malaq88](https://github.com/malaq88/CYDAlbumPlayer). Связь со сборкой не подтверждена

## Описание

Показывает альбомы по папкам на SD-карте и позволяет выбирать треки на экране.

## Назначение

Слушать музыку с карты памяти. В основной сборке русские названия треков отображаются с ошибками.

## Прошивки

| Файл | Тип | Особенности | Проверка на E32R28T |
|---|---|---|---|
| [CYDAlbumPlayer.ino.bin](CYDAlbumPlayer.ino.bin) | Приложение | Выбор альбомов и треков с SD-карты | Работает на E32R28T. Искажает русские названия треков |
| [CYDAlbumPlayer.ino.merged.bin](CYDAlbumPlayer.ino.merged.bin) | Образ с 0x0 | Выбор альбомов и треков с SD-карты | То же приложение с ошибкой кириллицы. Через USB отдельно не проверено |
| [CydAlbumPlayer.bin](%D0%92%D0%B0%D1%80%D0%B8%D0%B0%D0%BD%D1%82%D1%8B/Bluetooth/CydAlbumPlayer.bin) | Приложение | Вариант с выводом звука через Bluetooth | Есть замечания к работе |
| [sketch_sep6a.ino.merged.bin](%D0%92%D0%B0%D1%80%D0%B8%D0%B0%D0%BD%D1%82%D1%8B/Bluetooth/sketch_sep6a.ino.merged.bin) | Образ с 0x0 | Вариант с выводом звука через Bluetooth | Есть замечания к работе |
| [CYDAlbumPlayer.ino_flashed.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/Arduino%20flashed/CYDAlbumPlayer.ino_flashed.bin) | Приложение | Выбор альбомов и треков с SD-карты | Есть замечания к работе |

[Вся коллекция](../README.md)
