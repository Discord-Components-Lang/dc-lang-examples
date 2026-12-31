**English** · [Русский](README.ru.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/logo-dark.svg">
    <img alt="DC Lang" width="360" src=".github/logo-light.svg">
  </picture>
</p>

# DC Lang · Examples

Compare a template, its input and the resulting Discord payload without a bot token.

| .dc | JSON → | → JSON |
| --- | --- | --- |
| [Welcome](templates/Welcome.dc) | [Ada](input/Welcome.json) | [Message](expected/Welcome.json) |
| [Feedback](templates/Feedback.dc) | [{}](input/Feedback.json) | [Modal](expected/Feedback.json) |
| [Rewards](templates/Rewards.dc) | [Player](input/Rewards.json) | [Rewards](expected/Rewards.json) |

## Rust

Keep dc-lang-rust beside this checkout. With Rust 2024 support, run

```sh
cargo run --locked --manifest-path rust/Cargo.toml
```

The [runner](rust/src/main.rs) compares parsed JSON values. Change `show` to false to see the action row disappear and the comparison fail. Restore the input afterwards. Add three matching files named after the declaration. The runner discovers templates automatically. It checks generated component IDs for uniqueness and positivity before ignoring their values. All other fields must match. Review output changes before using `-- --update`.

## Python

Install a [wheel for your platform](https://github.com/Discord-Components-Lang/dc-lang-python/releases/tag/v0.1.1) and one SDK in a virtual environment. Run from the repository root.

```sh
python -m pip install ./dc_lang-0.1.1-*.whl
python python/check.py
python -m pip install discord.py==2.7.1
python python/discord_demo.py discord.py
```

The Rust and Python runners check three templates and the same [errors](errors.json). The [demo](python/discord_demo.py) calls the adapter with offline targets. Pass real interactions to greet and open_form in separate handlers. Choose discord.py, py-cord, disnake, nextcord or hikari. Keep discord.py and py-cord in separate environments. [SDK matrix](https://github.com/Discord-Components-Lang/dc-lang-python#discord).

[Apache License 2.0](LICENSE)

Import any expected/*.json locally with `dc-import expected/Rewards.json Rewards.dc`. Both example runners check the generated Imported template against the original payload after component ID normalization.


## Reusable message elements

```dc
component Greeting(user_name: String) {
    text("Hello, $user_name!")
}
message Welcome(first: String, second: String) {
    Greeting(user_name=first)
    Greeting(user_name=second)
}
```

Pass `{"first":"Ada","second":"Lin"}` to `Welcome` to produce two text elements. Components can call other components without recursion. Pass caller data explicitly. Only messages and modals appear as preview and render targets. Calls inside modals are invalid.

## Modules

[Modules.dc](templates/Modules.dc) imports three declarations from [shared.dc](templates/lib/shared.dc). Both runners compare the result to the [expected payload](expected/Modules.json).
