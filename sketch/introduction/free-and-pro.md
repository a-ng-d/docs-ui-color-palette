---
icon: unlock
---

# Understanding free and Pro

{% hint style="info" %}
The `/basic` vs `/pro` split — what's free, what needs a subscription, and why — is documented once for every UI Color Palette platform: see **[Understanding free and Pro](https://docs.ui-color-palette.com/introduction/free-and-pro)**. The volume limits and synchronization targets below are Sketch's own.
{% endhint %}

## Volume — capped on the free plan

| Item                       | `/basic` | `/pro`    |
| -------------------------- | -------- | --------- |
| Palettes per document      | 3        | Unlimited |
| Source colors              | 5        | Unlimited |
| Stops in a `Custom` set    | 8        | 24        |
| Color modes                | 2        | Unlimited |

{% hint style="info" %}
Unlike Figma and Penpot (which scope palettes **per page**), Sketch scopes palettes **per document** — the whole file shares the same set. Framer works the same way, per document.
{% endhint %}

## Synchronization

Syncing with your Sketch library, generating the palette documentation, and simulating the palette on a selection are `/pro` features. On `/basic`, you can still use them, paid with your monthly credits — see [Usage — credits on the free plan](https://docs.ui-color-palette.com/introduction/free-and-pro#usage-credits-on-the-free-plan) for how credits work.

On Sketch, it covers:

* [sync with the local variables and styles](../guides/sync-a-color-palette-to-the-local-library.md): variables (4 cdts per variable) and styles (2 cdts per style) created, updated, or deleted;
* [generate the palette documentation](https://docs.ui-color-palette.com/guides/generate-a-color-palette-documentation) as artboards in the document: 4, 6, or 8 cdts per source color and color mode for a simple palette, a detailed palette, or a color sheet;
* [simulate the palette on a selection](../guides/simulate-a-color-palette-on-a-selection.md): 2 cdts per layer whose color actually changes.

On `/pro`, credits are unlimited.

[Export to code](https://docs.ui-color-palette.com/guides/export-a-color-palette-to-code) in every format except CSS (native and DTCG tokens, Tailwind, SCSS, Less, Apple, Android, spreadsheets…) isn't paid in credits: it stays reserved for `/pro`.
