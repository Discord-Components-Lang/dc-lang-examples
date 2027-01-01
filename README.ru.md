<div align="center">
  <p><strong>Русский</strong> · <a href="README.md">English</a></p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/logo-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/logo-light.svg">
    <img alt="DC Lang" src=".github/logo-light.svg" width="420">
  </picture>
  <p>Сравните шаблон, входные данные и результат без токена бота.</p>
</div>

<div align="center">

[![DC Lang-0.6.0](https://img.shields.io/badge/DC_Lang-0.6.0-5865f2)](https://github.com/Discord-Components-Lang/.github/blob/main/spec/index.ru.md) [![Apache 2.0](https://img.shields.io/badge/license-Apache--2.0-286a92)](LICENSE)

<a href="#шаблоны-и-данные">Шаблоны и данные</a> · <a href="#rust">Rust</a> · <a href="#python">Python</a> · <a href="#модули">Модули</a> · <a href="#dc-lang-posts">dc-lang-posts</a>
</div>

---

## Шаблоны и данные

| .dc | JSON → | → JSON |
| --- | --- | --- |
| [Welcome](templates/Welcome.dc) | [Ada](input/Welcome.json) | [Сообщение](expected/Welcome.json) |
| [Feedback](templates/Feedback.dc) | [{}](input/Feedback.json) | [Форма](expected/Feedback.json) |
| [Rewards](templates/Rewards.dc) | [Player](input/Rewards.json) | [Rewards](expected/Rewards.json) |
| [Greetings](templates/Greetings.dc) | [JSON](input/Greetings.json) | [JSON](expected/Greetings.json) |
| [Modules](templates/Modules.dc) | [JSON](input/Modules.json) | [JSON](expected/Modules.json) |

## Rust

Положите dc-lang-rust рядом с этим каталогом. Понадобится Rust с поддержкой редакции 2024.

```sh
cargo run --locked --manifest-path rust/Cargo.toml
```

[Программа](rust/src/main.rs) сравнивает значения JSON. Поменяйте `show` на false, чтобы увидеть исчезновение ряда кнопок и ошибку сравнения. Затем верните исходное значение. Для нового примера назовите три файла по имени объявления. Программа находит шаблоны автоматически. У генерируемых ID компонентов проверяются положительность и уникальность. Остальные поля должны совпадать. Перед перезаписью эталонов через `-- --update` изучите изменения.

## Python

Установите [wheel для вашей платформы](https://github.com/Discord-Components-Lang/dc-lang-python/releases/tag/v0.3.0) и один SDK в отдельное виртуальное окружение. Запускайте из корня репозитория.

```sh
python -m pip install ./dc_lang-0.3.0-*.whl
python python/check.py
python -m pip install discord.py==2.7.1
python python/discord_demo.py discord.py
```

Обе программы на Rust и Python сверяют пять шаблонов и [ошибки](errors.json). [Демо](python/discord_demo.py) вызывает адаптер с локальными заглушками вместо Discord. Передайте реальные interaction в greet и open_form из разных обработчиков. Поддерживаются discord.py, py-cord, disnake, nextcord и hikari. Устанавливайте discord.py и py-cord в разные окружения. [Матрица SDK](https://github.com/Discord-Components-Lang/dc-lang-python/blob/main/README.ru.md#discord).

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

## dc-lang-posts

[Навык для Codex](skills/dc-lang-posts/SKILL.md) создаёт посты по описанию, тексту или JSON. Скачайте [dc-lang-posts-v1.0.0.zip](https://github.com/Discord-Components-Lang/dc-lang-examples/releases/download/dc-lang-posts-v1.0.0/dc-lang-posts-v1.0.0.zip) и wheel [dc-lang 0.3.0](https://github.com/Discord-Components-Lang/dc-lang-python/releases/tag/v0.3.0) для своей платформы. В каталоге загрузок с активным виртуальным окружением CPython 3.10+ выполните команды ниже.

```sh
python -m pip install ./dc_lang-0.3.0-*.whl
skills="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills"
unzip -n dc-lang-posts-v1.0.0.zip -d "$skills"
python -B "$skills/dc-lang-posts/scripts/test_posts.py"
```

Перезапустите Codex и попробуйте «$dc-lang-posts Сверстай напоминание принести карандаш, без картинки». Для иллюстраций нужен отдельный генератор. Проверки работают локально без токена и отправки сообщений.
