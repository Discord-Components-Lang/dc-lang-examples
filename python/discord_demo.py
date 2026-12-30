"""Use native SDK objects in handlers. The CLI substitutes offline targets."""
import asyncio
import sys
from pathlib import Path
from unittest.mock import AsyncMock

from dc_lang import TemplateFile
from dc_lang.discord import Adapter

TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
welcome = TemplateFile(TEMPLATES / "Welcome.dc")
feedback = TemplateFile(TEMPLATES / "Feedback.dc")


async def greet(adapter, interaction, name):
    payload = await welcome.render_async("Welcome", name=name)
    await adapter.respond(interaction, payload, ephemeral=True)
    await adapter.followup(interaction, payload, ephemeral=True)


async def open_form(adapter, interaction):
    await adapter.modal(interaction, await feedback.render_async("Feedback"))


async def offline(library):
    adapter = Adapter(library)
    channel, message, command, button = (AsyncMock() for _ in range(4))
    payload = await welcome.render_async("Welcome", "Ada")
    await adapter.send(channel, payload)
    await adapter.reply(message, payload)
    await greet(adapter, command, "Ada")
    await open_form(adapter, button)
    for target in (channel, message, command, button):
        print(target.method_calls)


if __name__ == "__main__":
    asyncio.run(offline(sys.argv[1] if len(sys.argv) > 1 else "discord.py"))
