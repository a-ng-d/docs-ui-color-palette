---
icon: unlock
---

# Understanding free and Pro

UI Color Palette is free to explore: every feature is open, so you can try it before subscribing, even the ones that require a subscription to apply. The line between free and Pro is drawn along four axes: **volume**, **usage**, **synchronization**, and **refinement**.

This applies the same way on every surface — Figma, Penpot, Sketch, Framer, and the Web App — only the vocabulary for a few items changes from one platform to another, as noted below.

## Discover everything for free

On the free `/basic` plan, you can:

* create palettes, import them from Coolors, Realtime Colors, or Color Hunt, extract colors from an image, and build color harmonies — at no cost;
* generate colors with AI, sync the palette with your tokens, variables, and styles, generate its documentation, simulate it on a selection, and copy the hexadecimal code of a shade or tint — with your monthly credits (see [Usage](#usage-credits-on-the-free-plan) below);
* preview the color modes — light, dark, and color-blindness variants — with a call to action to create one;
* preview the full palette (six steps, five source colors) from the AI, Image Palette, color wheel, and exploration tools before creating it;
* use the LCH, OKLCH, and HSL color spaces, chroma velocity, the protanomaly vision simulation, and foreground colors;
* see the WCAG 2.1 and APCA score of every shade;
* adjust the lightness and the contrast ratio of the scale, and use the alpha mode;
* start from the Tailwind, Material Design, Spectrum 1, and Spectrum 1 Neutral presets;
* publish palettes to the community;
* export to CSS.

## Volume — capped on the free plan

Free palettes are limited by volume. Upgrade to `/pro` to lift every cap.

| Item                                      | `/basic` | `/pro`    |
| ----------------------------------------- | -------- | --------- |
| Palettes per page or document (see below) | 3        | Unlimited |
| Source colors                             | 5        | Unlimited |
| Stops in a `Custom` set                   | 8        | 24        |
| Color modes                               | 2        | Unlimited |

{% hint style="info" %}
The cap is the same everywhere (3 on `/basic`, unlimited on `/pro`), but what it's scoped *to* is a genuine structural difference, not just naming:

* On [Figma](https://docs.ui-color-palette.com/figma/introduction/free-and-pro) and [Penpot](https://docs.ui-color-palette.com/penpot/introduction/free-and-pro): palettes are scoped **per page** — switching page gives you a different palette set.
* On [Sketch](https://docs.ui-color-palette.com/sketch/introduction/free-and-pro) and [Framer](https://docs.ui-color-palette.com/framer/introduction/free-and-pro): palettes are scoped **per document** — the whole file/project shares one set, with no page-level partitioning.

This follows each platform's own document model rather than being an arbitrary choice — see [platform capabilities](platform-capabilities.md).
{% endhint %}

## Usage — credits on the free plan

The actions that write something durable into your file, that call the AI, or that copy a hexadecimal code are paid for in **credits**, shown as **cdts**. On `/basic`, you get **100 cdts every month**; on `/pro`, credits are **unlimited** and none of this applies.

You pay for what an action actually produces, not a flat fee: a small palette or a small selection costs little, a large one costs more.

| Action                                                                                     | What is counted                                                   | Cost                |
| ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- | ------------------- |
| [Sync with styles](../guides/sync-a-color-palette-to-the-local-library.md)                 | each style created, updated, or deleted                            | 3 cdts              |
| [Sync with variables](../guides/sync-a-color-palette-to-the-local-library.md)              | each variable, in each mode, created or updated                    | 3 cdts              |
| [Sync with tokens](../guides/sync-a-color-palette-to-the-local-library.md) (Penpot)        | each token created, updated, or deleted                            | 3 cdts              |
| [Generate a simple palette](../guides/generate-a-color-palette-documentation.md)           | each source color, in each color mode, laid out in the document    | 4 cdts              |
| [Generate a detailed palette](../guides/generate-a-color-palette-documentation.md)         | each source color, in each color mode, laid out in the document    | 6 cdts              |
| [Generate a color sheet](../guides/generate-a-color-palette-documentation.md)              | each source color, in each color mode, laid out in the document    | 8 cdts              |
| Update a document, or switch its view                                                      | each source color regenerated                                      | same as its type    |
| Simulate the palette on a selection                                                        | each layer whose color actually changed                            | 2 cdts              |
| Copy the hexadecimal code of a shade or tint                                               | each copy                                                         | 2 cdts              |
| [Generate colors with AI](../guides/create-a-color-palette.md#generate-colors-with-ai)     | the AI tokens used, output tokens counting four times              | 1 cdt per 60 tokens |

For example, with a palette of 5 source colors, 6 stops, and a single color mode:

* a first sync with styles writes 30 styles: **90 cdts**; syncing again after editing 2 colors only counts the styles of those 2 colors; syncing again with nothing changed costs **0**;
* generating a simple palette lays out 5 colors: **20 cdts** (40 for a color sheet);
* simulating the palette on a selection where 40 layers change color: **80 cdts**;
* copying 5 hexadecimal codes: **10 cdts**;
* an AI generation usually costs around **31 cdts**.

How it works:

* **Before** an action, its button or menu item shows an estimate — for example `≈ 20 cdts`. If your balance is lower than the estimate, the action is locked and you can upgrade to `/pro`.
* **After** the action, the real cost is charged, and your balance counts down at the bottom of the plugin. Only what actually changed is counted: an up-to-date style, an unchanged layer, or a failed action costs nothing.
* An action that has started always completes. If it costs more than your remaining balance, your balance drops to 0 — never below — and stays there until the next renewal.
* Your credits renew **every month**; the date of the next renewal is shown in the plan details, at the bottom of the plugin. Unused credits don't carry over.

{% hint style="info" %}
Creating palettes, importing them, extracting colors from an image, and building color harmonies don't use any credit.
{% endhint %}

## Synchronization — reserved for Pro, or paid in credits

Syncing a palette with your design tool's own tokens, variables, and styles, and generating its documentation, are `/pro` features. On `/basic`, you can still use them, paid in credits (see [Usage](#usage-credits-on-the-free-plan) above). See [Sync a color palette to the local library](../guides/sync-a-color-palette-to-the-local-library.md) for what this means on each platform (local variables and styles on Figma and Sketch, tokens and styles on Penpot, color styles on Framer).

The exact mechanism and vocabulary vary per platform — see the [platform capabilities](platform-capabilities.md) page for the full matrix:

* generate the palette documentation (see [Generate a color palette documentation](../guides/generate-a-color-palette-documentation.md)) — inserted as frames on Figma, boards on Penpot, artboards on Sketch, or directly in the document on Framer;
* [export to code](../guides/export-a-color-palette-to-code.md) in every format except CSS (native and DTCG tokens, Tailwind, SCSS, Less, Apple, Android, spreadsheets…) on Figma, Penpot, and Sketch — this one isn't paid in credits and stays `/pro` only.

{% hint style="warning" %}
Framer supports export to code too, but a narrower format set: CSS, SCSS, Less, Tailwind (v3 and v4), and JSON tokens (native and DTCG) — no Apple, Android, or spreadsheet export. See [Export a color palette to code](../guides/export-a-color-palette-to-code.md) and [platform capabilities](platform-capabilities.md).
{% endhint %}

## Refinement — reserved for Pro

Advanced fine-tuning that isn't about volume also stays on `/pro`:

* the accessibility tools — contrast report (including the detailed WCAG grade and APCA recommendation shown when hovering a shade/tint), contrast intervals, pass/fail filters, and every vision simulation except protanomaly;
* the color spaces other than LCH, OKLCH, and HSL — LAB, OKLAB, HSV, HSLUV, and CMYK;
* hue and chroma on the scale, and hue and chroma shifting per color, including their distribution curves;
* the source colors lock;
* the named lightness scale presets other than Tailwind, Material Design, Spectrum 1, and Spectrum 1 Neutral (Material 3, Spectrum 2, Radix, Carbon…) — the `Custom` sets stay free, up to 8 stops (24 on `/pro`).
