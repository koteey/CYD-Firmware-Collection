# Сборник прошивок для CYD

Коллекция для **E32R28T / ESP32-2432S028R** с экраном 2,8″. В репозитории 114 файлов BIN. Для остальных проектов собраны ссылки и сведения о происхождении.

**[Скачать отдельные прошивки](BINARIES.md)** · [Компактная библиотека ZIP последнего релиза](https://github.com/koteey/CYD-Firmware-Collection/releases/latest/download/CYD-Binaries-Library.zip) · [Контрольные суммы](SHA256SUMS) · [Проверки](TESTS.md) · [MaterialLauncher](MaterialLauncher/) · [CYD Browser](CYD%20Browser/) · [Эмулятор для Windows x64](CYD%20Emulator/)

[MaterialLauncher v7 для E32R28T](MaterialLauncher/v7/) — полный образ и отдельное обновление по USB.

## Как выбрать файл

В **MaterialLauncher** лежат сборки форка, даже если в имени файла написано Launcher. В **Launcher** лежит оригинальный релиз bmorcelli 2.9.1 с SD-карты. Образы из **CYD Emulator** предназначены только для эмулятора.


- Для установленного лаунчера выбирай «Приложение». Размер свободного раздела зависит от разметки.
- Полный образ с адреса 0x0 содержит загрузчик и таблицу разделов. Перед записью сохрани резервную копию. Такой образ может заменить текущий лаунчер.
- Результаты относятся к конкретной плате. У других ревизий могут отличаться экран, тачскрин и распиновка. В архиве есть экспериментальные и нерабочие версии, замечания указаны в [таблице файлов](BINARIES.md).

## Проекты и авторы

В столбце BIN указано количество файлов в этом репозитории. Прочерк означает, что проект приведён для справки. Пометка SHA-256 означает совпадение с файлом релиза. Владелец репозитория может быть автором порта или хранителем архива. Предположения по названию отмечены отдельно.

| Проект | BIN | GitHub | Происхождение |
|---|---:|---|---|
| [ASCII-Aquarium](ASCII-Aquarium/) | 1 | [POWER-PILL](https://github.com/POWER-PILL/ASCII-Aquarium/releases/tag/v2.39) | Релиз v2.39 · SHA-256 |
| [Bad Apple](Bad%20Apple/) | 5 | koteey | Bad Apple!! для CYD |
| [BestCalc](BestCalc/) | 2 | — | Автор не установлен |
| Bruce | — | [BruceDevices](https://github.com/BruceDevices/firmware/releases/tag/1.16.1) | Совпали две сборки 1.16.1, остальные не подтверждены |
| [Chatik](Chatik/) | 3 | — | Автор не установлен |
| [cool-cyd](cool-cyd/) | 1 | — | Автор не установлен |
| [CYD Browser](CYD%20Browser/) | 8 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| [CYD Chess](CYD%20Chess/) | 1 | [larsi-org](https://github.com/larsi-org/cyd-chess) | Похожий проект, автор сборки не подтверждён |
| [CYD Emulator](CYD%20Emulator/) | 6 | koteey | QEMU, Espressif, адаптация под CYD |
| [CYD Media](CYD%20Media/) | 12 | [koteey](https://github.com/koteey) | Медиаплеер с microSD и Bluetooth-аудио. Версии 1.0–1.4 проверены на E32R28T, 1.5 — на ПК |
| [CYD Minesweeper](CYD%20Minesweeper/) | 1 | [koteey](https://github.com/koteey) | Нативный русскоязычный «Сапёр» с сенсорным управлением; приложение для MaterialLauncher |
| [CYD PC Monitor](CYD%20PC%20Monitor/) | 1 | [koteey](https://github.com/koteey) | Мониторинг ПК Windows по Wi-Fi; приложение для MaterialLauncher |
| [CYD Ready](CYD%20Ready/) | 1 | — | Автор не установлен |
| [CYD Storyteller](CYD%20Storyteller/) | 1 | [koteey](https://github.com/koteey) | Онлайн-сказочник с русским интерфейсом; приложение для MaterialLauncher |
| [CYD-Handheld](CYD-Handheld/) | 1 | [DynaMight1124](https://github.com/DynaMight1124/CYD-MiniTV-Launcher/releases/tag/release) | Релиз · SHA-256 |
| [CYDAlbumPlayer](CYDAlbumPlayer/) | 5 | [malaq88](https://github.com/malaq88/CYDAlbumPlayer) | Возможный оригинал по названию |
| [CYDPaint](CYDPaint/) | 1 | [samiralam5755](https://github.com/samiralam5755/quadever-firmware-assets/releases/tag/firmwares) | Совпал файл в каталоге QuadEver. Автор неизвестен |
| [E32R28T Games](E32R28T%20Games/) | 3 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| Evil-Project | — | [7h30th3r0n3](https://github.com/7h30th3r0n3/Evil-M5Project) | Вероятный исходный проект |
| [Flappy Bird](Flappy%20Bird/) | 1 | — | Автор не установлен |
| [Freq](Freq/) | 4 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| [GitHub CYD](GitHub%20CYD/) | 6 | [koteey](https://github.com/koteey) | Клиент GitHub для скачивания прошивок на microSD; 1.1 — обновление библиотеки ZIP; [1.2](GitHub%20CYD/README-v1.2.md) — инкрементальная синхронизация всех файлов main без обязательного ZIP; [1.3](GitHub%20CYD/README-v1.3.md) — быстрая сверка по кэшу хешей и отдельная полная проверка; [1.4](GitHub%20CYD/README-v1.4.md) — точечное обновление и откат с журналом microSD, без копирования всей библиотеки |
| HaleHound | — | [JesseCHale](https://github.com/JesseCHale/HaleHound-CYD) | Проект по названию |
| [IR-Test](IR-Test/) | 2 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| [Launcher](Launcher/) | 1 | [bmorcelli](https://github.com/bmorcelli/Launcher/releases/tag/2.9.1) | Оригинал с SD · SHA-256 |
| Marauder | — | [justcallmekoko](https://github.com/justcallmekoko/ESP32Marauder) | Вероятный исходный проект |
| [MaterialLauncher](MaterialLauncher/) | 29 | [bmorcelli](https://github.com/bmorcelli/Launcher) | Форк на базе Launcher 2.9.1 и 3.1.0, сборки koteey |
| [MFOS Generator](MFOS%20Generator/) | 1 | — | Автор не установлен |
| [MicroPython](MicroPython/) | 1 | [micropython](https://github.com/micropython/micropython) | Основной проект, сборщик неизвестен |
| [Minecraft MQTT](Minecraft%20MQTT/) | 3 | — | Автор не установлен |
| [MiniTV](MiniTV/) | 1 | [DynaMight1124](https://github.com/DynaMight1124/CYD-MiniTV-Launcher/releases/tag/release) | Релиз · SHA-256 |
| [MP3Player](MP3Player/) | 1 | — | Автор не установлен |
| [NerdMiner](NerdMiner/) | 1 | [BitMaker-hub](https://github.com/BitMaker-hub/NerdMiner_v2) | Вероятный исходный проект |
| [NESS](NESS/) | 1 | — | Автор не установлен |
| [QuadEver](QuadEver/) | 1 | [samiralam5755](https://github.com/samiralam5755/QuadEver-Launcher/releases/tag/V1.6.0) | Релиз V1.6.0 · SHA-256 |
| [Space Attack](Space%20Attack/) | 1 | — | Автор не установлен |
| [Tactility](Tactility/) | 1 | [TactilityProject](https://github.com/TactilityProject/Tactility/releases/tag/v0.7.0) | Релиз v0.7.0 · SHA-256 |
| [Terminal](Terminal/) | 2 | [envenomator](https://github.com/envenomator/cyd_terminal) | Похожий проект, связь со сборкой не подтверждена |
| [Tetris](Tetris/) | 1 | — | Автор не установлен |
| [Weather Grrl](Weather%20Grrl/) | 1 | [samiralam5755](https://github.com/samiralam5755/quadever-firmware-assets/releases/tag/firmwares) | Совпал файл в каталоге QuadEver. Автор неизвестен |
| WiFi-Hash-Monster | — | [ATOMNFT](https://github.com/ATOMNFT/CYD-WiFi-Hash-Monster-Port-Flasher) | G4lile0 — исходный проект, ATOMNFT — установщик порта |
| [Пульт](%D0%9F%D1%83%D0%BB%D1%8C%D1%82/) | 2 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |

## Уточнения и лицензии

Если знаешь автора или первоисточник, приложи в Issues ссылку на проект и имя файла. Для точного сопоставления пригодится SHA-256. У отдельных проектов свои условия распространения. Ссылки на оригиналы и файлы лицензий приведены рядом с соответствующими сборками.
