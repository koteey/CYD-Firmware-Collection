# Сборник прошивок для CYD

Коллекция для **E32R28T / ESP32-2432S028R** с экраном 2,8″. В репозитории 40 файлов BIN. Для остальных проектов собраны ссылки и сведения о происхождении.

**[Скачать отдельные прошивки](BINARIES.md)** · [Контрольные суммы](SHA256SUMS) · [Другие проверки](TESTS.md) · [MaterialLauncher](MaterialLauncher/) · [CYD Browser](CYD%20Browser/)

## Как выбрать файл

- Для установленного лаунчера выбирай «Приложение». Размер свободного раздела зависит от разметки.
- Полный образ с адреса 0x0 содержит загрузчик и таблицу разделов. Перед записью сохрани резервную копию. Такой образ может заменить текущий лаунчер.
- Результаты относятся к конкретной плате. У других ревизий могут отличаться экран, тачскрин и распиновка. В архиве есть экспериментальные и нерабочие версии, замечания указаны в [таблице файлов](BINARIES.md).

## Проекты и авторы

В столбце BIN указано количество файлов в этом репозитории. Прочерк означает, что проект приведён для справки. Пометка SHA-256 означает совпадение с файлом релиза. Владелец репозитория может быть автором порта или хранителем архива. Предположения по названию отмечены отдельно.

| Проект | BIN | GitHub | Происхождение |
|---|---:|---|---|
| ASCII-Aquarium | — | [POWER-PILL](https://github.com/POWER-PILL/ASCII-Aquarium/releases/tag/v2.39) | Релиз v2.39 · SHA-256 |
| Bad Apple | — | — | Автор не установлен |
| BestCalc | — | — | Автор не установлен |
| Bruce | — | [BruceDevices](https://github.com/BruceDevices/firmware/releases/tag/1.16.1) | Совпали две сборки 1.16.1, остальные не подтверждены |
| [CardCraft](CardCraft/) | 2 | [therezor](https://github.com/therezor/card-craft) | Основа порта на CYD · REZOR |
| Chatik | — | — | Автор не установлен |
| cool-cyd | — | — | Автор не установлен |
| [CYD Browser](CYD%20Browser/) | 2 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| CYD Chess | — | [larsi-org](https://github.com/larsi-org/cyd-chess) | Похожий проект, автор сборки не подтверждён |
| CYD Ready | — | — | Автор не установлен |
| CYD-Handheld | — | [DynaMight1124](https://github.com/DynaMight1124/CYD-MiniTV-Launcher/releases/tag/release) | Релиз · SHA-256 |
| CYDAlbumPlayer | — | [malaq88](https://github.com/malaq88/CYDAlbumPlayer) | Возможный оригинал по названию |
| CYDPaint | — | [samiralam5755](https://github.com/samiralam5755/quadever-firmware-assets/releases/tag/firmwares) | Совпал файл в каталоге QuadEver. Автор неизвестен |
| [E32R28T Games](E32R28T%20Games/) | 3 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| Evil-Project | — | [7h30th3r0n3](https://github.com/7h30th3r0n3/Evil-M5Project) | Вероятный исходный проект |
| Flappy Bird | — | — | Автор не установлен |
| [Freq](Freq/) | 4 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| HaleHound | — | [JesseCHale](https://github.com/JesseCHale/HaleHound-CYD) | Проект по названию |
| [IR-Test](IR-Test/) | 2 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |
| Launcher | — | [bmorcelli](https://github.com/bmorcelli/Launcher/releases/tag/2.9.1) | Оригинал с SD · SHA-256 |
| Marauder | — | [justcallmekoko](https://github.com/justcallmekoko/ESP32Marauder) | Вероятный исходный проект |
| [MaterialLauncher](MaterialLauncher/) | 25 | [bmorcelli](https://github.com/bmorcelli/Launcher) | Форк на базе Launcher 2.9.1, сборки koteey |
| MFOS Generator | — | — | Автор не установлен |
| MicroPython | — | [micropython](https://github.com/micropython/micropython) | Основной проект, сборщик неизвестен |
| Minecraft MQTT | — | — | Автор не установлен |
| MiniTV | — | [DynaMight1124](https://github.com/DynaMight1124/CYD-MiniTV-Launcher/releases/tag/release) | Релиз · SHA-256 |
| MP3Player | — | — | Автор не установлен |
| MP3Player Bluetooth | — | — | Автор не установлен |
| NerdMiner | — | [BitMaker-hub](https://github.com/BitMaker-hub/NerdMiner_v2) | Вероятный исходный проект |
| NESS | — | — | Автор не установлен |
| QuadEver | — | [samiralam5755](https://github.com/samiralam5755/QuadEver-Launcher/releases/tag/V1.6.0) | Релиз V1.6.0 · SHA-256 |
| Space Attack | — | — | Автор не установлен |
| Tactility | — | [TactilityProject](https://github.com/TactilityProject/Tactility/releases/tag/v0.7.0) | Релиз v0.7.0 · SHA-256 |
| Terminal | — | [envenomator](https://github.com/envenomator/cyd_terminal) | Похожий проект, связь со сборкой не подтверждена |
| Tetris | — | — | Автор не установлен |
| Weather Grrl | — | [samiralam5755](https://github.com/samiralam5755/quadever-firmware-assets/releases/tag/firmwares) | Совпал файл в каталоге QuadEver. Автор неизвестен |
| WiFi-Hash-Monster | — | [ATOMNFT](https://github.com/ATOMNFT/CYD-WiFi-Hash-Monster-Port-Flasher) | G4lile0 — исходный проект, ATOMNFT — установщик порта |
| [Пульт](%D0%9F%D1%83%D0%BB%D1%8C%D1%82/) | 2 | [koteey](https://github.com/koteey) | Локальная сборка коллекции |

## Уточнения и лицензии

Если знаешь автора или первоисточник, приложи в Issues ссылку на проект и имя файла. Для точного сопоставления пригодится SHA-256. У отдельных проектов свои условия распространения. Ссылки на оригиналы и файлы лицензий приведены рядом с соответствующими сборками.
