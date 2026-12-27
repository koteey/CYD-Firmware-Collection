CYD Media 1.5   /   E32R28T

CYM и Bluetooth

Для MaterialLauncher используй CYD-Media-1.5.bin. Видеоплеер читает кадры CYM блоками до 4 КиБ. Включение Bluetooth по-прежнему занимает часть памяти даже при возврате на TX. Для проверки запусти один ролик сначала с Bluetooth, потом с TX без перезагрузки. Если воспроизведение прервётся, сфотографируй экран с кодом CYM, номером кадра после запуска или перемотки и показаниями памяти.

Слева от шкалы отображается прошедшее время, справа — длительность. Знак ~ обозначает оценку, --:-- означает неизвестную длительность. Конвертер 1.5 сохраняет в CYM номер кадра и общее количество кадров для точного времени. Старые CYM совместимы, у длинных файлов без меток длительность оценивается по первым 40 кадрам. При перемотке прогресс в CYM считается по позиции в файле, отсюда возможное расхождение времени при выборе позиции и после перехода. Громкость по-прежнему указана в процентах.

English
CYM streams through a 4 KiB input buffer. The timeline shows elapsed and total time. ~ marks an estimate. Older CYM files remain playable. CYD-Convert-1.5.exe adds frame timestamps and duration. If playback fails, capture the CYM code, frame number and memory figures.

Музыка из текущей папки

Открой песню. Внизу справа находятся две независимые кнопки. Бирюзовый цвет означает, что режим включён. При первом запуске оба режима выключены. Выбор сохраняется при выходе из трека или переходе к следующему.

«Авто» запускает следующую песню, когда текущая закончится. В обычном режиме порядок совпадает со списком на карте. После последнего трека плеер вернётся к файлам.
«Микс» ставит выбранную песню первой и перемешивает остальные песни текущей папки. В очередь попадают треки со всех страниц без подпапок и скрытых файлов. Каждый трек встречается один раз. Включи обе кнопки, чтобы прослушать папку в случайном порядке без ручного переключения.
«Назад» закрывает плеер. Кнопки << и >> двигаются по очереди, в том числе в случайном режиме.

При выборе Bluetooth открой трек на CYD. Поддерживаются команды AVRCP Play, Pause, Stop, Next и Previous. Если наушники или колонка отдельно отправляют Fast Forward и Rewind, каждая команда перемещает позицию на 5% вперёд или назад. Назначение кнопок и жестов зависит от устройства. После Stop выбери трек на экране. Видеоплеер по-прежнему управляется с экрана.

English
Auto plays the next song until the end of the current folder. Shuffle keeps the selected track first, then plays each remaining song once in random order. Enable both for hands-free shuffle. Teal indicates an enabled mode. Subfolders and hidden files are skipped. The previous and next buttons follow the current queue. Open a song on CYD to use Bluetooth AVRCP Play, Pause, Stop, Next and Previous. Separate Fast Forward and Rewind commands move by 5% per press if the connected device sends them.

Управление воспроизведением

Музыка. Под именем файла отображается спектр звука 320 × 60 пикселей. Слева низкие частоты, справа высокие. Уровни 40 полос рассчитываются по 512 отсчётам до регулятора громкости. Под спектром расположена шкала позиции, ниже — громкость. Коснись шкалы в нужном месте или перетащи ползунок. Перемотка срабатывает после отпускания.

Видео и GIF. Коснись нижней трети экрана, чтобы открыть панель. Верхняя шкала перематывает, нижняя регулирует громкость. Во время воспроизведения панель скрывается через 3 секунды. Нажатие по центру ставит на паузу и открывает панель. После перемотки на паузе коснись центра, чтобы продолжить. Звук видео есть у CYM. Сами GIF, MJPEG, MP4 и MOV проигрываются без звуковой дорожки. При смене громкости настройка общая для всех выходов.

WAV и FLAC с известной длиной перематываются по отсчётам, MP4, MOV и GIF — по кадрам. В MP2, MP3, CYM и MJPEG позиция приблизительная и зависит от размера кадров. Длинные GIF могут перематываться медленно, поскольку требуется восстановить предыдущие кадры. Конвертер от 1.2 подходит.

Bluetooth Classic A2DP

Для обновления через MaterialLauncher выбери CYD-Media-1.5.bin. Стирать память не нужно. Если стереть NVS или всю флеш-память, пары и настройки пропадут. Конвертер и файлы CYM от версии 1.1 подходят.

1. Включи режим сопряжения на колонке или наушниках. Если устройство уже подключено к телефону, отключи его от телефона.
2. Внизу списка файлов нажми SPEAKERS или TX, затем Bluetooth и «Поиск». Подожди около 10 секунд. Плеер показывает и другие устройства Bluetooth Classic, выбирай только знакомую колонку или наушники по имени и адресу.
3. Нажми на нужную строку. После подключения появится список файлов. Начни с небольшой громкости на колонке и проверь Tone.mp3 или Проверка.cym из CYD-Test.zip.
4. В меню Bluetooth кнопка «Пары» открывает до 8 сохранённых устройств. Нажми имя для подключения. Для удаления нажми X и подтверди. Если приёмник потерял ключ, удали пару с обеих сторон и повтори поиск.
5. Если последним выходом был Bluetooth, при запуске плеер попытается восстановить связь. Отмена пропускает попытку. BT ... означает, что Bluetooth выбран, но связи нет. При открытии аудиофайла или CYM плеер попробует подключиться снова. Для смены выхода нажми кнопку BT ... и выбери TX или SPEAKERS.

Передача звука идёт с CYD на один A2DP-приёмник. Режим приёма музыки с телефона и LE Audio не поддерживаются. Звук сводится в моно, оба канала Bluetooth получают один сигнал. Возможна задержка звука относительно видео. Звук видео доступен в CYM. Короткие MJPEG MP4/MOV по-прежнему воспроизводятся без звука. Применяется стандартное сопряжение без ввода кода, для старых устройств используется PIN 0000. При работающем Bluetooth для больших кадров, GIF и FLAC может не хватить оперативной памяти. В этом случае попробуй CYD-Convert-1.5.exe.

English
In MaterialLauncher use CYD-Media-1.5.bin without erasing NVS. Put headphones or a speaker in pairing mode. Tap the output button at the bottom, Bluetooth, Scan, then your device. Select a known A2DP receiver by name and address. Tap Saved to reconnect or X to forget. Up to eight receivers are remembered. If Bluetooth was selected, the player tries the most recent receiver on startup. BT ... means disconnected. Opening audio or CYM retries the connection. Erasing NVS clears pairing data. Audio is mono duplicated to both channels. Bluetooth latency may affect video sync. LE Audio and phone-to-CYD streaming are not supported. Legacy PIN 0000 only.




Установка
Для MaterialLauncher выбери CYD-Media-1.5.bin. Для полной прошивки по USB используй CYD-Media-1.5.factory.bin с адреса 0x0. Полный образ заменяет загрузчик и таблицу разделов. Перед ним сохрани резервную копию. Два файла подряд прошивать не нужно.

Распакуй CYD-Test.zip на microSD FAT32. Можно добавлять свои папки и файлы. При первом запуске нажимай на метки в углах экрана. Повторная калибровка — коротко нажми BOOT в списке файлов.

Список файлов
• SD перечитывает карту. В папке кнопка слева сверху поднимает на уровень выше.
• RU / EN меняет язык. Нижние стрелки листают страницы. Кнопка с номером страницы меняет фильтр. GIF находится в разделе фото.
• Кнопка выхода открывает выбор SPEAKERS, TX и Bluetooth. Язык, громкость и выход сохраняются. По умолчанию выбран SPEAKERS, громкость 3 из 10.
• Музыка — нажми на шкалу громкости. Кнопки << и >> выбирают предыдущий и следующий файл той же категории, II ставит на паузу.
• Фото, GIF и видео — верхняя полоса возвращает к списку, левый и правый края переключают файлы. Центр ставит видео или GIF на паузу, для фото закрывает просмотр.

Звук
SPEAKERS — штатный разъём с усилителем, моно, DAC GPIO26, включение через GPIO4. TX — ШИМ на GPIO1 для пассивного пьезоизлучателя между TX и GND либо подходящего входа усилителя с фильтром. Обычный динамик 4–8 Ом напрямую к TX не подключай. При старте через TX идут сообщения загрузчика, возможен треск. На время прошивки отключай внешнюю нагрузку с TX.
Схема платы — https://www.lcdwiki.com/res/E32R28T/2.8inch_ESP32-32E_E32R28T_E32N28T_User_Manual.pdf

Прямо с карты
• JPG/JPEG baseline, PNG, BMP, QOI. Лучше подготовить 320 × 240. Для GIF максимум 320 × 240, сложная прозрачность и восстановление фона могут отображаться с артефактами.
• MP3, MP2, FLAC и WAV PCM 8/16 бит. Моно или стерео, до 48 кГц, на выходе моно 8 бит. Для FLAC с большими блоками может не хватить памяти.
• MJPG/MJPEG 10 кадров/с, короткие MP4 и MOV с кодеком MJPEG без воспроизведения звуковой дорожки. Кадр до 48 КиБ. Индекс контейнера должен помещаться в ОЗУ. Для обычных MP4 с H.264, H.265, звуком или длинных роликов используй конвертер.
• CYM — видео со звуком, 320 × 240, 10 кадров/с, моно 16 кГц. Скорость зависит от карты и сложности кадров.

CYD-Convert-1.5.exe для Windows
Запусти и выбери файлы или перетащи их на EXE. Требуются ffmpeg.exe и ffprobe.exe в PATH или рядом с программой. Подойдут доступные этой сборке FFmpeg форматы, например MKV, AVI, WebM, MP4, OGG, M4A, AAC, TIFF и WebP. Защищённые и неподдерживаемые кодеки не конвертируются. Анимированный WebP и APNG берутся как одно фото. Результат появится в подпапке CYD рядом с оригиналами. Фото сохраняются в JPG, аудио в WAV, видео и GIF в CYM. Скопируй результат на карту. Для FAT32 дели большие ролики на части до 4 ГБ. На ПК нужно место для результата и временной звуковой дорожки.

Тесты
В CYD-Test.zip есть тестовые полосы с движением и короткий тон. Начни с небольшой громкости. У native.mp4 звука нет, у Проверка.cym есть. Сборка и проверка файлов выполнены на ПК. На E32R28T прошивка ещё не проверена.

English
Use CYD-Media-1.5.bin with MaterialLauncher or flash CYD-Media-1.5.factory.bin at 0x0 over USB after backing up. The full image replaces the bootloader and partition table. Extract CYD-Test.zip onto a FAT32 microSD. Tap the calibration marks on first boot. Press BOOT in the file list to recalibrate. Tap RU to switch to English. Bottom arrows change pages. Tap the page number to change category and SPEAKERS to switch to TX.
Use the onboard SPEAKERS connector for a low-impedance speaker. TX is PWM for a passive piezo or a filtered amplifier input. Never connect a 4–8 ohm speaker directly to TX. Tap the lower third of a video or GIF for controls. Drag the upper slider to seek, the lower one to change volume. On the music screen the same sliders sit below a 320 × 60 spectrum. Release to seek. Position is approximate for MP2, MP3, CYM and raw MJPEG. Tap the top of a picture or video to return, sides to skip and centre to pause or close a still.
Native support includes baseline JPEG, PNG, BMP, QOI, GIF up to 320 × 240, MP2/MP3, FLAC, 8/16-bit PCM WAV up to 48 kHz, raw MJPEG and short MJPEG MP4/MOV without sound. Memory limits apply. For H.264, HEVC or video with sound, drop files onto CYD-Convert-1.5.exe with ffmpeg.exe and ffprobe.exe on PATH or beside it. Copy the resulting CYD folder to the card. CYM uses 320 × 240 at 10 fps and mono 16 kHz audio.
