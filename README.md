# Simple Browser - Android (Kivy)

Android-версия браузера Simple Browser на фреймворке Kivy.

## Требования

- Python 3.9+
- Android SDK
- Buildozer
- Kivy

## Установка

```bash
# Установите зависимости
pip install -r requirements.txt

# Сборка APK
buildozer android debug

# Или с помощью скрипта
python build.py
```

## Структура проекта

```
android/
├── main.py              # Основной код приложения
├── buildozer.spec       # Конфигурация Buildozer
├── requirements.txt    # Зависимости
└── build.py            # Скрипт сборки
```

## Функции

- Адресная строка с автодополнением
- Навигация (назад, вперед, обновить)
- Закладки
- История посещений
- Тёмная/светлая тема
- Меню настроек

## Особенности

- Использует нативный Android WebView
- Адаптировано для мобильных устройств
- Поддержка жестов

## Сборка вручную

```bash
# Инициализация Buildozer
buildozer init

# Сборка
buildozer android debug

# APK будет в bin/
```
