---
icon: unlock
---

# Understanding free and Pro

{% hint style="info" %}
The `/basic` vs `/pro` split — what's free, what needs a subscription, and why — is documented once for every UI Color Palette platform: see **[Understanding free and Pro](https://docs.ui-color-palette.com/introduction/free-and-pro)**. The volume limits and synchronization targets below are Figma's own.
{% endhint %}

## Volume — capped on the free plan

| Item                       | `/basic` | `/pro`    |
| -------------------------- | -------- | --------- |
| Palettes per page          | 3        | Unlimited |
| Source colors              | 5        | Unlimited |
| Stops in a `Custom` set    | 8        | 24        |
| Color modes                | 2        | Unlimited |

{% hint style="info" %}
Palettes are scoped **per page** on Figma — switching page gives you a different palette set. Penpot works the same way, per page; Framer and Sketch scope palettes per document instead.
{% endhint %}

## Synchronization

Syncing with your Figma library, generating the palette documentation, and simulating the palette on a selection are `/pro` features. On `/basic`, you can still use them, paid with your monthly credits — see [Usage — credits on the free plan](https://docs.ui-color-palette.com/introduction/free-and-pro#usage-credits-on-the-free-plan) for how credits work.

On Figma, it covers:

* [sync with the local variables and styles](../guides/sync-a-color-palette-to-the-local-library.md): variables (4 cdts per variable and mode) and styles (2 cdts per style) created, updated, or deleted;
* [generate the palette documentation](https://docs.ui-color-palette.com/guides/generate-a-color-palette-documentation) as frames in the document: 4, 6, or 8 cdts per source color and color mode for a simple palette, a detailed palette, or a color sheet;
* [simulate the palette on a selection](../guides/simulate-a-color-palette-on-a-selection.md): 2 cdts per layer whose color actually changes.

On `/pro`, credits are unlimited.

[Export to code](https://docs.ui-color-palette.com/guides/export-a-color-palette-to-code) in every format except CSS (native and DTCG tokens, Tailwind, SCSS, Less, Apple, Android, spreadsheets…) isn't paid in credits: it stays reserved for `/pro`.
