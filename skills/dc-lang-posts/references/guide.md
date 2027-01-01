# Choosing a post layout

## Runtime constraints in dc-lang 0.3.0

- Declare `message Post(day: String) { text("## $day") }`. Use `${object.field}` for fields. Pass arbitrary copy as a String value to avoid interpreting dollar signs, quotes and escapes. Use snake_case for parameters (camelCase triggers DC003). Avoid reserved names such as text, label and item. Supply at most two positional arguments, then use named arguments.
- Count up to 40 typed components after loops and conditions, including nested components, and 4000 UTF-16 code units across text content per message. Measure with `len(s.encode("utf-16-le")) // 2`. Another container does not reset the budget. Split between complete blocks, then paragraphs or sentences. Keep links, code fences and their explanations together. Check each resulting message. Do not silently truncate.
- A section takes one to three text children and one accessory such as a thumbnail or button. For text alone use text directly. Keep containers nonempty. Use one to ten media per media_gallery. For buttons use an action_row of up to five. Use link with a supplied URL, or primary with an agreed unique custom_id for a real handler. A rendered button implements no handler.
- On a compile error check component placement, names and argument types. On a render error check the actual data, empty branches, total text and duplicate custom_id values after expansion. A missing attachment needs a matching regular file including case. Never substitute a private CDN link.

## Editorial choices

For a reminder one line may suffice. Use a container to group a topic, a section when a specific detail needs an accessory, and separator() when the reader moves from explanation to a different task. Put context before a gallery if it tells readers what to look for. Lead with the image when the image itself is the news. Put a shared action at the end, or keep a local action beside its topic.

These are tendencies in adapted examples. Among 1164 training and 293 held-out posts after exclusions, text preceded the first gallery in 140/172 and 35/46 posts containing both. The last typed node was a button in 88/106 and 22/26 posts with buttons. Separators co-occurred with containers in 143/146 and 32/32 posts with separators. These counts describe structure, not reader engagement.

## Worked requests

- “Напомни принести карандаш, без картинки.” → `message Note { text("Захватите карандаш.") }` → a single text display, no files.
- “Анонс мастерской с двумя темами и ссылкой на расписание.” → [club.dc](club.dc) with [sample parameters](club.json) → one heading, two lines from Session, a divider and one link. Replace the example.org test destination before real use.
- “Предложи найти кратеры на Луне, добавь иллюстрацию.” → [moon.dc](moon.dc) → a heading, observing question and one gallery item. Generate moon.png separately and run `python scripts/check.py references/moon.dc Moon --files images`.
- `{"flags":32768,"components":[{"type":10,"content":"Старт"}]}` → `message Imported { text("Старт") }` → same text with a generated component ID.

## Import and illustration details

For legacy exports keep the raw record. In a separate payload map content to text, embeds to ordered title, description, fields, image and footer blocks, then preserve existing components. Resolve local files once and append unrepresented attachments in order. Keep forwarded material distinct. Confirm ambiguous order. Flag unsupported metadata, missing media, emoji substitutions and static replacements for polls. Skip empty service events unless explicitly needed. Never imply interaction or exact fidelity after adaptation.

For the Moon example generate a wide cut-paper scene with a teal telescope on a ridge pointing at a bright crescent, dark blue sky, clear silhouettes and no lettering. For other briefs choose one focal point tied to the copy, wide for a gallery cover or centered for a square thumbnail. Use an available image generator with a sanitized prompt. Save the real image under its matching format and basename, add a short meaningful description and bind attachment:// plus that exact name. Decode the file and inspect a narrow preview with the surrounding copy. Check cropping, contrast and whether important information survives without the image. If no generator is available provide the prompt and pending filename, return a tested text-only variant and mark the illustrated version incomplete.
