# CYD Emulator

**[Скачать эмулятор для Windows x64](https://github.com/koteey/CYD-Firmware-Collection/raw/refs/heads/main/CYD%20Emulator/CYD-Emulator-Win64.zip)** · [Исходники QEMU с изменениями](qemu-cyd-source.zip)

**Категория** — Эмуляция и тестирование

**Авторы** — разработчики QEMU и Espressif. Адаптация под CYD из проекта Antigravity, автор адаптации не установлен.

## Запуск

1. Установи Python 3.10+ с Tkinter и командой `python` в PATH.
2. Распакуй архив в папку с правом записи. Оставь 2 ГиБ для виртуальной SD.
3. Скачай [тестовый образ Chatik](Для%20эмулятора/Chatik/chatiks_cpp1_merged.bin). Открой `Start.cmd` и выбери BIN или перетащи его на `Start.cmd`.

Эмулятор запускает прошивку ESP32 на ПК. Экран CYD открывается в окне SDL, мышь имитирует касания. Сеть отключена. Работа на реальной плате может отличаться. **Образы из этой папки не прошивай на физическую плату.**

Полные образы до 4 МиБ должны содержать загрузчик по адресу `0x1000` и таблицу разделов по адресу `0x8000`. Для отдельных приложений ESP-IDF до 1280 КиБ используется загрузчик и таблица из Chatik (`boot.dat`). Совместимость зависит от разметки прошивки.

Изменения флеш-памяти сбрасываются при выходе. Исходный BIN остаётся без изменений. Файл `sdcard.img` сохраняется между запусками. Чтобы создать чистую карту, закрой эмулятор и переименуй этот файл.

## Сборка

Основа — [Espressif QEMU](https://github.com/espressif/qemu/tree/7411393a2f61e6f0b05af00276d30780769e0839). В архиве исходников учтены изменения дисплея ILI9341, SPI, GPIO, SD и звука. Скрипты запуска поставляются в открытом виде в архиве Windows. Лицензии находятся в `COPYING` и `licenses`.

Параметры сборки в MSYS2 MinGW64 из каталога рядом с распакованным `qemu-src` (зависимости см. в документации QEMU, нужен SDL2):

```sh
mkdir qemu-build && cd qemu-build
../qemu-src/configure --target-list=xtensa-softmmu --enable-sdl --disable-fdt --disable-docs --disable-gtk --disable-werror --disable-capstone --disable-slirp
ninja qemu-system-xtensa.exe
```

## Прошивки

| Файл | Тип | Особенности | Проверка на E32R28T |
|---|---|---|---|
| [chatiks_cpp1_merged.bin](%D0%94%D0%BB%D1%8F%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D0%B0/Chatik/chatiks_cpp1_merged.bin) | Для эмулятора | Проверка экрана чата и ввода сообщений | Не для платы |
| [minecruftt_cpp_merged.bin](%D0%94%D0%BB%D1%8F%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D0%B0/Minecraft/minecruftt_cpp_merged.bin) | Для эмулятора | Проверка запуска игрового клиента. Различия вариантов nofail и merged не подтверждены | Не для платы |
| [minecruftt_cpp_merged_merged.bin](%D0%94%D0%BB%D1%8F%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D0%B0/Minecraft/minecruftt_cpp_merged_merged.bin) | Для эмулятора | Проверка запуска игрового клиента. Различия вариантов nofail и merged не подтверждены | Не для платы |
| [minecruftt_cpp_nofail.bin](%D0%94%D0%BB%D1%8F%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D0%B0/Minecraft/minecruftt_cpp_nofail.bin) | Для эмулятора | Проверка запуска игрового клиента. Различия вариантов nofail и merged не подтверждены | Не для платы |
| [minecruftt_cpp_nofail_merged.bin](%D0%94%D0%BB%D1%8F%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D0%B0/Minecraft/minecruftt_cpp_nofail_merged.bin) | Для эмулятора | Проверка запуска игрового клиента. Различия вариантов nofail и merged не подтверждены | Не для платы |
| [minecruftt_merged.bin](%D0%94%D0%BB%D1%8F%20%D1%8D%D0%BC%D1%83%D0%BB%D1%8F%D1%82%D0%BE%D1%80%D0%B0/Minecraft/minecruftt_merged.bin) | Для эмулятора | Проверка запуска игрового клиента. Различия вариантов nofail и merged не подтверждены | Не для платы |

[Вся коллекция](../README.md)
