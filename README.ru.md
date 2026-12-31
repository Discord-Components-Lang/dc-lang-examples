[English](README.md) · **Русский**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/logo-dark.svg">
    <img alt="DC Lang" width="360" src=".github/logo-light.svg">
  </picture>
</p>

# DC Lang · Examples

Сравните шаблон, входные данные и результат без токена бота.

| .dc | JSON → | → JSON |
| --- | --- | --- |
| [Welcome](templates/Welcome.dc) | [Ada](input/Welcome.json) | [Сообщение](expected/Welcome.json) |
| [Feedback](templates/Feedback.dc) | [{}](input/Feedback.json) | [Форма](expected/Feedback.json) |
| [Rewards](templates/Rewards.dc) | [Player](input/Rewards.json) | [Rewards](expected/Rewards.json) |

## Rust

Положите dc-lang-rust рядом с этим каталогом. Понадобится Rust с поддержкой редакции 2024.

```sh
cargo run --locked --manifest-path rust/Cargo.toml
```

[Программа](rust/src/main.rs) сравнивает значения JSON. Поменяйте `show` на false, чтобы увидеть исчезновение ряда кнопок и ошибку сравнения. Затем верните исходное значение. Для нового примера назовите три файла по имени объявления. Программа находит шаблоны автоматически. У генерируемых ID компонентов проверяются положительность и уникальность. Остальные поля должны совпадать. Перед перезаписью эталонов через `-- --update` изучите изменения.

## Python

Установите [wheel для вашей платформы](https://github.com/Discord-Components-Lang/dc-lang-python/releases/tag/v0.1.1) и один SDK в отдельное виртуальное окружение. Запускайте из корня репозитория.

```sh
python -m pip install ./dc_lang-0.1.1-*.whl
python python/check.py
python -m pip install discord.py==2.7.1
python python/discord_demo.py discord.py
```

Обе программы на Rust и Python сверяют три шаблона и [ошибки](errors.json). [Демо](python/discord_demo.py) вызывает адаптер с локальными заглушками вместо Discord. Передайте реальные interaction в greet и open_form из разных обработчиков. Поддерживаются discord.py, py-cord, disnake, nextcord и hikari. Устанавливайте discord.py и py-cord в разные окружения. [Матрица SDK](https://github.com/Discord-Components-Lang/dc-lang-python/blob/main/README.ru.md#discord).

[Apache License 2.0](LICENSE)

Импортируйте готовый JSON командой `dc-import expected/Rewards.json Rewards.dc`. Оба проверочных скрипта рендерят шаблон Imported и сравнивают результат с оригиналом после нормализации числовых ID компонентов.


## Повторное использование элементов

```dc
component Greeting(user_name: String) {
    text("Hello, $user_name!")
}
message Welcome(first: String, second: String) {
    Greeting(user_name=first)
    Greeting(user_name=second)
}
```

Передайте `{"first":"Ada","second":"Lin"}` в `Welcome`. Два вызова создают два текста. Компоненты могут вызывать друг друга без рекурсии. Передавайте данные через параметры. В превью и при отправке выбирайте сообщение или форму. Внутри формы вызовы запрещены.

## Модули

[Modules.dc](templates/Modules.dc) импортирует три объявления из [shared.dc](templates/lib/shared.dc). Оба сценария проверки сравнивают результат с [эталоном](expected/Modules.json).
