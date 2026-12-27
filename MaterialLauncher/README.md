# MaterialLauncher

**[Скачать v7 для E32R28T](v7/)** · Полный образ и обновление по USB с проверкой разметки.

**Категория** — Лаунчеры · Форки

**Автор форка** — [koteey](https://github.com/koteey). Основа — [bmorcelli](https://github.com/bmorcelli/Launcher)/Launcher

## Описание

Форк Launcher 2.9.1 (v1) и 3.1.0 (v2, v3, v6 и v7) с изменённым интерфейсом. Основная сборка поддерживает русский язык, передачу файлов по USB-UART и проверку BIN на SD-карте.

## Назначение

Устанавливать приложения и управлять файлами на карте. Возможности ранних сборок отличаются.

## Установка и лицензия

[Версия v2](v2/) основана на Launcher 3.1.0. Основа v1 — [bmorcelli/Launcher 2.9.1](https://github.com/bmorcelli/Launcher/releases/tag/2.9.1).

Файл v1 — [MateralLauncherDev-v1.bin](MateralLauncherDev-v1.bin). Имя сохранено как в исходной сборке. Это полный образ с загрузчиком для адреса 0x0. Он заменяет таблицу разделов. Сначала сделай резервную копию.

Все файлы в этой папке относятся к форку, включая сборки с именами Launcher и firmware. В папке «Версии» находятся промежуточные сборки. Оригинальный релиз доступен по ссылке выше.

[Лицензия исходного проекта](LICENSE)

## Прошивки

| Файл | Тип | Особенности | Проверка на E32R28T |
|---|---|---|---|
| [MateralLauncherDev-v7.bin](v7/MateralLauncherDev-v7.bin) | Образ с 0x0 | Только LCDWIKI E32R28T | Запуск проверен после обновления по USB. Полный образ с 0x0 не проверялся |
| [MateralLauncherDev-v6.bin](v6/MateralLauncherDev-v6.bin) | Образ с 0x0 | Только LCDWIKI E32R28T | На плате не проверено |
| [MateralLauncherDev-v3.bin](v3/MateralLauncherDev-v3.bin) | Образ с 0x0 | Только LCDWIKI E32R28T | На плате не проверено |
| [MateralLauncherDev-v2.bin](v2/MateralLauncherDev-v2.bin) | Образ с 0x0 | Форк Launcher 3.1.0 | На плате не проверено |
| [MateralLauncherDev-v1.bin](MateralLauncherDev-v1.bin) | Образ с 0x0 | Основной релиз форка с русским меню и обменом через USB | Основная сборка |
| [launcher-CYD-2432S028-easteregg-jpeg-fixed.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/JPEG/launcher-CYD-2432S028-easteregg-jpeg-fixed.bin) | Образ с 0x0 | По имени сборки — отображение JPEG | Отдельно не проверено |
| [launcher-CYD-2432S028-jpeg-readswapped-favs.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/JPEG/launcher-CYD-2432S028-jpeg-readswapped-favs.bin) | Образ с 0x0 | По имени сборки — отображение JPEG | Отдельно не проверено |
| [launcher-CYD-2432S028-jpeg-swapbytes-favs-easteregg.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/JPEG/launcher-CYD-2432S028-jpeg-swapbytes-favs-easteregg.bin) | Образ с 0x0 | По имени сборки — отображение JPEG | Отдельно не проверено |
| [launcher-CYD-2432S028-f62066f7.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D1%8F%20%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F/launcher-CYD-2432S028-f62066f7.bin) | Образ с 0x0 | Архивная версия лаунчера. Отличия не установлены | Отдельно не проверено |
| [launcher-CYD-2432S028-factory.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D1%8F%20%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F/launcher-CYD-2432S028-factory.bin) | Образ с 0x0 | Архивная версия лаунчера. Отличия не установлены | Отдельно не проверено |
| [launcher-CYD-2432S028-firmware.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%91%D0%B0%D0%B7%D0%BE%D0%B2%D0%B0%D1%8F%20%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F/launcher-CYD-2432S028-firmware.bin) | Приложение | Архивная версия лаунчера. Отличия не установлены | Отдельно не проверено |
| [launcher-CYD-2432S028-web-dashboard-controller.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%92%D0%B5%D0%B1-%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81/launcher-CYD-2432S028-web-dashboard-controller.bin) | Образ с 0x0 | По имени сборки — панель управления в браузере | Отдельно не проверено |
| [launcher-CYD-2432S028-web-jpeg-converter.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%92%D0%B5%D0%B1-%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81/launcher-CYD-2432S028-web-jpeg-converter.bin) | Образ с 0x0 | По имени сборки — преобразование JPEG в веб-интерфейсе | Отдельно не проверено |
| [launcher-CYD-2432S028-webui-fixed-stop-controller.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%92%D0%B5%D0%B1-%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81/launcher-CYD-2432S028-webui-fixed-stop-controller.bin) | Образ с 0x0 | По имени сборки — остановка веб-интерфейса | Отдельно не проверено |
| [Launcher-CYD-2432S028.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%94%D0%BE%20%D0%BE%D0%B1%D0%BD%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F/Launcher-CYD-2432S028.bin) | Образ с 0x0 | Архивная версия лаунчера. Отличия не установлены | Отдельно не проверено |
| [launcher-CYD-2432S028-fav-copy-image-fixed.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D0%B7%D0%B1%D1%80%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5/launcher-CYD-2432S028-fav-copy-image-fixed.bin) | Образ с 0x0 | По имени сборки — копирование картинки избранного | Отдельно не проверено |
| [launcher-CYD-2432S028-favs-folder.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D0%B7%D0%B1%D1%80%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5/launcher-CYD-2432S028-favs-folder.bin) | Образ с 0x0 | По имени сборки — папка избранного | Отдельно не проверено |
| [launcher-CYD-2432S028-favs-progress-drawing-jpeg.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D0%B7%D0%B1%D1%80%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5/launcher-CYD-2432S028-favs-progress-drawing-jpeg.bin) | Образ с 0x0 | По имени сборки — индикатор выполнения и отрисовка JPEG | Отдельно не проверено |
| [launcher-CYD-2432S028-favs-scan-jpeg-render.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D0%B7%D0%B1%D1%80%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5/launcher-CYD-2432S028-favs-scan-jpeg-render.bin) | Образ с 0x0 | По имени сборки — поиск избранного и показ JPEG | Отдельно не проверено |
| [launcher-CYD-2432S028-material-ui-easteregg.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81/launcher-CYD-2432S028-material-ui-easteregg.bin) | Образ с 0x0 | По имени сборки — оформление интерфейса | Отдельно не проверено |
| [launcher-CYD-2432S028-fixed-firmware.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D1%81%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F/launcher-CYD-2432S028-fixed-firmware.bin) | Приложение | Архивная версия лаунчера. Отличия не установлены | Отдельно не проверено |
| [launcher-CYD-2432S028-fixed.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%98%D1%81%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F/launcher-CYD-2432S028-fixed.bin) | Образ с 0x0 | Архивная версия лаунчера. Отличия не установлены | Отдельно не проверено |
| [launcher-CYD-2432S028-pan-arrows-branding-fixed.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%9C%D0%B0%D1%81%D1%88%D1%82%D0%B0%D0%B1%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5/launcher-CYD-2432S028-pan-arrows-branding-fixed.bin) | Образ с 0x0 | По имени сборки — стрелки перемещения изображения | Отдельно не проверено |
| [launcher-CYD-2432S028-pan-arrows-mlauncher.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%9C%D0%B0%D1%81%D1%88%D1%82%D0%B0%D0%B1%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5/launcher-CYD-2432S028-pan-arrows-mlauncher.bin) | Образ с 0x0 | По имени сборки — стрелки перемещения изображения | Отдельно не проверено |
| [launcher-CYD-2432S028-navigation-text-firmware.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%9D%D0%B0%D0%B2%D0%B8%D0%B3%D0%B0%D1%86%D0%B8%D1%8F/launcher-CYD-2432S028-navigation-text-firmware.bin) | Приложение | По имени сборки — подписи навигации | Отдельно не проверено |
| [launcher-CYD-2432S028-navigation-text-fixed.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%9D%D0%B0%D0%B2%D0%B8%D0%B3%D0%B0%D1%86%D0%B8%D1%8F/launcher-CYD-2432S028-navigation-text-fixed.bin) | Образ с 0x0 | По имени сборки — подписи навигации | Отдельно не проверено |
| [launcher-CYD-2432S028-viewer-controls.bin](%D0%92%D0%B5%D1%80%D1%81%D0%B8%D0%B8/%D0%9F%D1%80%D0%BE%D1%81%D0%BC%D0%BE%D1%82%D1%80/launcher-CYD-2432S028-viewer-controls.bin) | Образ с 0x0 | По имени сборки — управление просмотрщиком | Отдельно не проверено |
| [firmware.bin](%D0%A1%D0%B1%D0%BE%D1%80%D0%BA%D0%B0%20PlatformIO/firmware.bin) | Приложение | Сборка PlatformIO с тем же приложением, что и в основном релизе | Отдельно не проверено |
| [firmware.factory.bin](%D0%A1%D0%B1%D0%BE%D1%80%D0%BA%D0%B0%20PlatformIO/firmware.factory.bin) | Образ с 0x0 | Сборка PlatformIO с тем же приложением, что и в основном релизе | Отдельно не проверено |

[Вся коллекция](../README.md)

## Обновление от 26.12.2026 (только E32R28T, USB)

[Обновление MaterialLauncher v2 — батарея, страницы избранного, категории и SVG](v2/E32R28T-update-2026-12-26/). Архив содержит app-only образ; обновление через USB на 0x10000 после проверки таблицы разделов, не обычная установка прошивки с microSD. Предыдущие сборки сохранены.
