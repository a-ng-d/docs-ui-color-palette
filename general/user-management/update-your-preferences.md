---
icon: ballot-check
---

# Update your preferences

You can configure your `Preferences` in the <i class="fa-user">:user:</i> `User menu`.

{% hint style="info" %}
The synchronization behavior preferences (deep sync of styles, variables, and tokens) follow the synchronization itself: a <mark style="color:yellow;">`/pro`</mark> feature, available on the <mark style="color:yellow;">`/basic`</mark> plan as long as you have credits left. See [Understanding free and Pro](https://docs.ui-color-palette.com/introduction/free-and-pro#usage-credits-on-the-free-plan).
{% endhint %}

The preferences available depend on which local library mechanisms your platform supports (see [Sync a color palette to the local library](../guides/sync-a-color-palette-to-the-local-library.md)):

* **The synchronization behavior between the palette and local styles** (all platforms).\
  If enabled, the styles in the group matching the shades/tints in the palette are updated, and every style that does not match a shade/tint is deleted. The group name will be the palette one.\
  If disabled, every style that does not match a shade/tint is preserved.
* **The synchronization behavior between the palette and local variables** ([Figma](https://docs.ui-color-palette.com/figma/user-management/update-your-preferences) and [Sketch](https://docs.ui-color-palette.com/sketch/user-management/update-your-preferences) only — Penpot and Framer don't expose this preference, since Penpot syncs to design tokens instead and Framer has no variables concept).\
  If enabled, the variables in the collection matching the shades/tints in the palette are updated, and every variable that does not match a shade/tint is deleted. The collection name will be the palette one.\
  If disabled, every variable that does not match a shade/tint is preserved.

  {% hint style="warning" %}
  On Sketch specifically, variables are matched by their name, not by an identifier: after renaming a source color, the next sync creates new variables, which lose the link with the published ones. See [Update your preferences on Sketch](https://docs.ui-color-palette.com/sketch/user-management/update-your-preferences).
  {% endhint %}
* **The synchronization behavior between the palette and tokens** ([Penpot](https://docs.ui-color-palette.com/penpot/user-management/update-your-preferences) only — the only platform with native design tokens).\
  If enabled, the tokens in the sets matching the shades/tints in the palette are updated, and every token of those sets that does not match a shade/tint is deleted, including tokens you added by hand.\
  If disabled, every token that does not match a shade/tint is preserved.
* The language of the UI:
  * English (US)
  * French (France)
  * Portuguese (Brazil)
  * Chinese (Simplified)
  * Japanese (Japan)
  * Korean (Korea)
  * Spanish (Spain)
