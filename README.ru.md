<p align="center">
  <img src="docs/logo.png" width="112" height="112" alt="Логотип UI">
</p>

<h1 align="center">UI</h1>

<p align="center"><a href="README.md">English</a> · <b>Русский</b></p>

<p align="center"><b>Одна кнопка.</b> Вставьте ключ своего сервиса — и подключайтесь.<br>
Клиент для подписок и конфигураций Xray на iPhone, iPad, Mac, Android, Android TV, Windows и Linux.</p>

<p align="center">
  <a href="https://uiapp.org/"><img src="https://img.shields.io/badge/Сайт-uiapp.org-ff6a00?style=flat-square" alt="Сайт"></a>
  <a href="https://uiapp.org/help/"><img src="https://img.shields.io/badge/Справка-как_пользоваться-2a2928?style=flat-square" alt="Справка"></a>
  <a href="https://uiapp.org/help/#report-problem"><img src="https://img.shields.io/badge/Сообщить_о_проблеме-из_приложения-2a2928?style=flat-square" alt="Сообщить о проблеме"></a>
  <a href="https://ui-panel.org/docs/"><img src="https://img.shields.io/badge/Провайдерам-документация-2a2928?style=flat-square" alt="Провайдерам"></a>
  <img src="https://img.shields.io/badge/App_Store-готовится-555555?style=flat-square" alt="App Store — готовится">
</p>

<p align="center">
  <img src="docs/screen-1.png" width="260" alt="Главный экран: стеклянная кнопка включения, подключено">
  <img src="docs/screen-2.png" width="260" alt="Окно «Вставьте ключ»: подписка добавляется из буфера одним нажатием">
  <img src="docs/screen-3.png" width="260" alt="Самый быстрый сервер и список серверов">
</p>

UI не продаёт подписки и не связан ни с одним сервисом: ключ (ссылку подписки) вы получаете у своего сервиса — в
боте или личном кабинете — и вставляете в приложение. Дальше приложение само выбирает самый быстрый сервер и
переходит на рабочий, если текущий перестал отвечать.

## Скачать

### Телефоны, планшеты, телевизоры

| Система | Ссылка |
|:--|:--|
| iPhone, iPad, Mac | App Store — готовится |
| Android | [UI.apk](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI.apk) — подходит всем устройствам |
| Android TV, старые приставки | [UI-armeabi-v7a.apk](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-armeabi-v7a.apk) |

Отдельные сборки поменьше: [arm64-v8a](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-arm64-v8a.apk) —
почти все современные телефоны, [x86_64](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-x86_64.apk) —
эмуляторы и редкие планшеты.

### Компьютеры

| Система | Файл |
|:--|:--|
| Windows 10 и 11 (x64) | [UI-windows-x64.zip](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-windows-x64.zip) |
| Windows на ARM | [UI-windows-arm64.zip](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-windows-arm64.zip) |
| Linux (x64) | [UI-linux-x64.tar.gz](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-linux-x64.tar.gz) |
| Linux (ARM64) | [UI-linux-arm64.tar.gz](https://github.com/uiapp-org/ui-platforms/releases/download/latest/UI-linux-arm64.tar.gz) |

Все версии — на странице [выпусков](https://github.com/uiapp-org/ui-platforms/releases). Контрольные суммы — в файле
`SHA256SUMS` каждого выпуска: `shasum -a 256 -c SHA256SUMS` на Mac и Linux, `Get-FileHash` в PowerShell на Windows.

**Windows.** Программа пока не подписана сертификатом издателя: при первом запуске Windows покажет окно
«Система Windows защитила ваш компьютер» — нажмите «Подробнее», затем «Выполнить в любом случае». Режиму «Туннель»
нужны права администратора.

**Linux.** Распакуйте архив и запустите установщик: `tar -xzf UI-linux-x64.tar.gz`, затем `sudo ./install.sh`
в распакованной папке. Программа встанет в `/opt/uiapp` и появится в меню приложений.

## Обновления

Приложение само сообщает о новой версии: на главном экране появляется плашка «Вышла новая версия» с кнопкой
«Обновить». На iPhone, iPad и Mac обновление приходит из App Store.

На Android можно обновляться и через [Obtainium](https://github.com/ImranR98/Obtainium): импортируйте
[obtainium.json](obtainium.json) или добавьте источник вручную:

| Настройка | Значение |
|:--|:--|
| Источник | `https://github.com/uiapp-org/ui-platforms` |
| Фильтр названий выпусков | `^Android v[0-9]+\.[0-9]+\.[0-9]+$` |
| Фильтр APK | `^UI\.apk$` |
| Проверять последний тег (Verify Latest Tag) | **выключено** — у Android и компьютеров свои номера версий |

Все версии для Android подписаны одним и тем же ключом, поэтому новая встаёт поверх старой, подписки сохраняются.

## Что умеет

| | Телефоны и ТВ | Компьютеры |
|:--|:-:|:-:|
| **Подписки** — по ссылке, из буфера одним нажатием, по QR-коду, кнопкой «Подключить» у сервиса; обновляются сами | ✅ | ✅ |
| **Свои серверы** — отдельная ссылка сервера (`vless://`, `vmess://`, `trojan://`, `ss://`, `hysteria2://`, `wireguard://`, `socks://`), несколько ссылок или готовая конфигурация Xray; попадают в группу «Свои серверы» | ✅ | ✅ |
| **Настоящая задержка** — меряется через каждый сервер с вашего устройства: сервер, который принимает соединение, но не пропускает трафик, показан как «нет ответа» | ✅ | ✅ |
| **Самый быстрый сервер** — приложение замеряет задержку и подключается к лучшему | ✅ | ✅ |
| **Переход на рабочий сервер**, если текущий перестал пропускать трафик | ✅ | ✅ |
| **Профили маршрутизации** — что открывать напрямую, что через сервер, что блокировать | ✅ | ✅ |
| **Готовые конфигурации Xray** из подписки, в том числе с балансировщиком | ✅ | ✅ |
| **Дробление пакетов, шум, уплотнение, выбор DNS** | ✅ | ✅ |
| **Выбор приложений**, которые идут через сервер | Android | ✅ |
| **Режим работы** — весь трафик («Туннель») или только браузеры и программы с системным прокси | — | ✅ |
| **Защита от утечек** — без подключения программы не выходят в интернет | Android, iPhone | Windows |
| **Перенос подписки на телевизор** по QR-коду, в той же сети Wi-Fi | ✅ | ✅ |
| **Резервная копия** подписок в файле под паролем | ✅ | ✅ |
| **Оформление** — светлое и тёмное, пять языков: русский, English, فارسی, 简体中文, Türkmençe | ✅ | ✅ |

**Протоколы:** VLESS (в том числе Reality и XTLS Vision), VMess, Trojan, Shadowsocks, Hysteria 2, WireGuard, SOCKS,
а также готовые конфигурации Xray в JSON. Ядро — Xray.

## Сервисам

Сервис может оформить приложение под себя: логотип рядом с названием подписки, свой цвет, объявления,
напоминания о продлении и уведомления пользователям. Подробно — в [документации для провайдеров](https://ui-panel.org/docs/),
тарифы и кабинет — там же.

## Проблемы и предложения

Напишите прямо из приложения: «Настройки» → «Помощь» → «Сообщить о проблеме». Можно приложить журнал подключения —
адреса серверов, ссылки и ключи из него убираются ещё на устройстве. Ответы на частые вопросы — в
[справке](https://uiapp.org/help/#faq).

## Документы

[Условия использования](https://uiapp.org/terms/) · [Политика конфиденциальности](https://uiapp.org/privacy/) ·
[Лицензии сторонних компонентов](https://uiapp.org/licenses/)

Исходного кода в этом репозитории нет — только сборки, ссылки и сведения о выпусках.
© 2026 SCULPTURE STUDIO LIMITED · [privacy@uiapp.org](mailto:privacy@uiapp.org)
