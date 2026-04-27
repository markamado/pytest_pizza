# 🧪 UI Test Automation Project (Selenium + Pytest)

## 📌 О проекте
Данный проект содержит автотесты для веб-приложения, реализованные с использованием Selenium WebDriver и Pytest.

Цель проекта — продемонстрировать практические навыки автоматизации тестирования:
- написание автотестов
- работа с Pytest и фикстурами
- организация структуры тестового проекта
- настройка окружения и конфигурации
- использование логирования и вспомогательных утилит

---

## 🚀 Технологии и инструменты

- Python  
- Pytest  
- Selenium WebDriver  
- Selenoid  
- Makefile  
- Flake8  

---

## 📂 Структура проекта
<pre>

final_modul/
│
├── src/
│   ├── fixtures/        # фикстуры (инициализация браузера и др.)
│   └── utils/           # утилиты и логирование
│
├── tests/
│   ├── bonus_program/   # тесты бонусной программы
│   ├── first_flow/      # основные пользовательские сценарии
│   └── promocode/       # тесты промокодов
│
├── conftest.py          # глобальные фикстуры
├── pytest.ini           # конфигурация pytest
├── browsers.json        # настройки браузеров
├── environment.yml      # зависимости проекта
├── Makefile             # команды для запуска
├── junit.xml            # отчёт тестов
├── .flake8              # настройки линтера
└── README.md
```
</pre>
---

## ▶️ Запуск проекта

### 1. Установка зависимостей

```bash
conda env create -f environment.yml
conda activate ---

## ▶️ Запуск проекта

### 1. Установка зависимостей

```bash
conda env create -f environment.yml
conda activate <env_name>