---
description: >-
  Export your color palette as design tokens (native, DTCG, Style Dictionary),
  CSS, SCSS, Less, Tailwind v3 and v4, SwiftUI, UIKit, Compose or Android XML.
icon: code
---

# Export a color palette to code (CSS, Tailwind, tokens, Swift)

{% hint style="info" %}
Export to code is available on every platform, but the format list differs: Figma, Penpot, and Sketch get the full set documented on this page. **Framer** gets a narrower set — CSS, SCSS, Less, Tailwind (v3 and v4), and JSON tokens (native and DTCG) only, no Apple, Android, or spreadsheet export — see [Export a color palette to code on Framer](https://docs.ui-color-palette.com/framer/guides/export-a-color-palette-to-code). See [platform capabilities](../introduction/platform-capabilities.md) for the full matrix.
{% endhint %}

## Color space and file names

Every format that lets you pick a color space writes its values in [`OKLCH`](../glossary.md#oklch) by default: CSS, SCSS, Less, DTCG tokens, and Tailwind v4. You can still switch to another space; the choice is always listed in the same order — [`OKLCH`](../glossary.md#oklch), [`LCH`](../glossary.md#lch), [`P3`](../glossary.md#p3), [`RGB`](../glossary.md#rgb), `HEX`, [`HSL`](../glossary.md#hsl) — and each format only shows the spaces it supports.

Every downloaded file follows the same naming pattern: `<palette>.<role>.<ext>`, where `<palette>` is the palette name in kebab-case. A palette named `Brand Palette` downloads, for example, as `brand-palette.primitives.css`; an unnamed palette uses its default name. A format that produces several files downloads them together as `<palette>.zip`.

| Format | Downloaded file |
| --- | --- |
| CSS | `<palette>.primitives.css` |
| SCSS | `<palette>.primitives.scss` |
| Less | `<palette>.primitives.less` |
| Native tokens | `<palette>.tokens.json` |
| DTCG tokens, one color mode | `<palette>.primitives.tokens.json` |
| DTCG tokens, several color modes | `<palette>.zip` |
| Style Dictionary v3 | `<palette>.primitives.json` |
| Universal | `<palette>.primitives.json` |
| Tailwind v3 | `<palette>.tailwind.config.js` |
| Tailwind v4 | `<palette>.tailwind.css` |
| SwiftUI, UIKit | `<palette>.Primitives.swift` |
| Compose | `<palette>.Primitives.kt` |
| Android XML | `<palette>.primitives.xml` |
| CSV | `<palette>.zip` |

{% stepper %}
{% step %}
## <i class="fa-lock">:lock:</i> Export as design tokens (JSON)

{% hint style="danger" %}
Exporting design tokens is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

{% tabs %}
{% tab title="Native tokens" %}
You can export every color shade/tint (including the source color) to a **JSON** file on your computer. This file can be imported to **Tokens Studio** or **Penpot**. The purpose is to add more semantics to the shades/tints. Learn more about [Tokens Studio](https://tokens.studio/studio) and [Penpot](https://penpot.app/collaboration/design-tokens).

The export file follows this model:

{% code overflow="wrap" %}
```json
{
  "$themes": [
    {
      "name": "Color Mode Name 1",
      "group": "Modes",
      "description": "",
      "selectedTokenSets": {
        "Palette Name/Color Mode Name 1": "enabled"
    },
    {
      "name": "Color Mode Name 2",
      "group": "Modes",
      "description": "",
      "selectedTokenSets": {
        "Palette Name/Color Mode Name 2": "enabled"
    },
    ...
  ],
  "$metadata": {
    "activeThemes": [],
    "tokenSetOrder": [
      "Palette Name/Color Mode Name 1",
      "Palette Name/Color Mode Name 2",
      ...
    ],
    "activeSets": []
  },
  "Palette Name/Color Mode Name 1": {
    "sourceColorName.stopName": {
      "$type": "color",
      "$value": "#f4f1b1",
      "$description": "Shade/Tint color with 96.0% of lightness"
    },
    ...
  },
  ...
}
```
{% endcode %}
{% endtab %}

{% tab title="DTCG tokens" %}
**DTCG** is a W3C group working on standardizing and stabilizing the token format across platforms, tools, technologies, etc. The format is nowadays the most agnostic one and will be in the future an indispensable one; however, it is an ongoing project.

{% hint style="info" %}
Values are written in [`OKLCH`](../glossary.md#oklch) by default. You can switch them to [`RGB`](../glossary.md#rgb) values.
{% endhint %}

{% hint style="info" %}
As of version 5.2.4, WCAG and APCA contrast ratios are included in the `$extensions` property of each shade.
{% endhint %}

{% hint style="info" %}
As of version 5.3.5, the export follows the [DTCG resolver spec](https://www.designtokens.org/schemas/2025.10/resolver.json). `Color modes` are no longer nested inside a shade's `$extensions` — each mode gets its own complete token set, tied together by a resolver file.
{% endhint %}

{% hint style="warning" %}
As of version 5.3.5, `DTCG tokens` only export primitives. Semantic tokens aren't included yet in this format, unlike the other export formats on this page.
{% endhint %}

If your palette has a single `Color mode`, the export produces one file (that can be used for [Terrazzo](https://terrazzo.app/) or [Style Dictionary 5.3 or later](https://styledictionary.com/)):

* `<palette>.primitives.tokens.json`, for example `brand-palette.primitives.tokens.json` (`primitives.tokens.json` through the MCP server): every color shade/tint

{% code overflow="wrap" %}
```json
{
  "Source Color Name": {
    "Stop Name": {
      "$type": "color",
      "$value": {
        "colorSpace": "oklch",
        "components": [
          0.945,
          0.082,
          106
        ],
        "hex": "#f4f1b1"
      },
      "$description": "Shade/Tint color with 96.0% of lightness — WCAG 7.13:1 (AAA) · APCA Lc 79.5 (content text)",
      "$extensions": {
        "com.uicp.wcag": {
          "light": { "score": "AAA", "ratio": 7.13 },
          "dark": { "score": "AAA", "ratio": 8.02 }
        },
        "com.uicp.apca": {
          "light": { "score": 79.5, "recommendation": "CONTENT_TEXT" },
          "dark": { "score": 82.63, "recommendation": "CONTENT_TEXT" }
        }
      }
    },
    ...
  },
  ...
}
```
{% endcode %}

In `RGB`, `colorSpace` is `srgb` and `components` hold the red, green, and blue channels from 0 to 1.

If your palette has several `Color modes`, each mode is exported as its own `color-mode-name.primitives.tokens.json` file, packaged in a `<palette>.zip` archive alongside a `tokens.resolver.json` file:

{% code overflow="wrap" %}
```json
{
  "$schema": "https://www.designtokens.org/schemas/2025.10/resolver.json",
  "version": "2025.10",
  "name": "Palette Name",
  "description": "Palette description",
  "modifiers": {
    "color-mode": {
      "contexts": {
        "color-mode-name-1": [
          { "$ref": "./color-mode-name-1.primitives.tokens.json" }
        ],
        "color-mode-name-2": [
          { "$ref": "./color-mode-name-2.primitives.tokens.json" }
        ]
      },
      "default": "color-mode-name-1"
    }
  },
  "resolutionOrder": [{ "$ref": "#/modifiers/color-mode" }]
}
```
{% endcode %}

{% hint style="info" %}
The `default` mode is the first `Color mode` of the palette. A resolver-aware tool (such as [Terrazzo](https://terrazzo.app/)) reads `tokens.resolver.json` to merge the right primitives file for the active mode.
{% endhint %}
{% endtab %}

{% tab title="Style Dictionary v3" %}
You can export every color shade/tint (including the source color) to a **JSON** file on your computer. This file is compliant with a basic configuration of the **Style Dictionary v3** tool. It is a legacy format because [Style Dictionary has introduced the DTCG format](https://styledictionary.com/info/tokens/), so you can refer to the **DTCG** tokens in order to use them on **Style Dictionary 5.3 or later**.

The export file follows this model:

{% code overflow="wrap" %}
```json
{
  "color": {
    "Source Color Name": {
      "Color Mode Name": {
        "Stop Name": {
          "value": "#c4bbff",
          "comment": "Shade/Tint color with 80.2% of lightness",
          "type": "color"
        },
        ...
      },
      ...
    },
    ...
  }
}
```
{% endcode %}
{% endtab %}

{% tab title="Universal" %}
{% hint style="success" %}
The JSON file format is ideal for design tokens because it can be easily handled.
{% endhint %}

You can export every color shade/tint (including the source color) to a **JSON** file on your computer. This file includes every color space value to enable a large gamut of handling.

The export file follows this model:

{% code overflow="wrap" %}
```json
{
  "Color Mode Name": {
    "Source Color Name": {
      "Stop Name": {
        "rgb": {
          "r": 196,
          "g": 187,
          "b": 255
        },
        "gl": {
          "r": 0.769,
          "g": 0.733,
          "b": 1
        },
        "lch": {
          "l": 78,
          "c": 36,
          "h": 297
        },
        "oklch": {
          "l": 0.823,
          "c": 0.095,
          "h": 290
        },
        "lab": {
          "l": 78,
          "a": 17,
          "b": -33
        },
        "oklab": {
          "l": 0.823,
          "a": 0.033,
          "b": -0.089
        },
        "hsl": {
          "h": 247,
          "s": 100,
          "l": 86
        },
        "hsluv": {
          "h": 270,
          "s": 99,
          "l": 78
        },
        "hex": "#ffeeee",
        "description": "Shade/Tint color with 80.2% of lightness",
        "type": "color shade/tint"
      },
      ...
      "type": "color"
    },
    ...
    "type": "color mode"
  },
  ...
  "type": "color palette"
}
```
{% endcode %}
{% endtab %}
{% endtabs %}
{% endstep %}

{% step %}
## Export as stylesheet (CSS, SCSS, LESS)

{% tabs %}
{% tab title="CSS Custom Properties" %}
{% hint style="info" %}
CSS is the default export and the only format available for free. Every other format requires the `/pro` plan.
{% endhint %}

You can export every color shade/tint to a **CSS** file on your computer. The modes can be applied via the `:root` selector. Learn more about CSS4 Custom Properties on the [Mozilla documentation.](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_cascading_variables/Using_CSS_custom_properties)

{% hint style="info" %}
Values are written in [`OKLCH`](../glossary.md#oklch) by default. You can switch them to [`LCH`](../glossary.md#lch), [`P3`](../glossary.md#p3), [`RGB`](../glossary.md#rgb), `HEX`, or [`HSL`](../glossary.md#hsl) values.
{% endhint %}

The export file follows this model:

{% code overflow="wrap" %}
```css
/* Color Mode Name */
:root[data-theme="color-mode-name"] {
  /* Source Color Name */
  --source-color-name-stop-name: oklch(86% 0.069 286);
  ...
  --source-color-name-source: oklch(95% 0.204 107);
}
...
```
{% endcode %}
{% endtab %}

{% tab title="SCSS・/pro" %}
{% hint style="danger" %}
Exporting SCSS variables is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

You can export every color shade/tint to a **SCSS** file on your computer. The color modes can be applied via the `:root` or a specific class selector. Learn more about **Sass** variables on the [official documentation](https://sass-lang.com/documentation/variables/).

{% hint style="info" %}
Values are written in [`OKLCH`](../glossary.md#oklch) by default. You can switch them to [`LCH`](../glossary.md#lch), [`RGB`](../glossary.md#rgb), `HEX`, or [`HSL`](../glossary.md#hsl) values.
{% endhint %}

The export file follows this model:

{% code overflow="wrap" %}
```scss
// Color Mode Name
@mixin color-mode-name {
  // Source Color Name
  --source-color-name-stop-name: oklch(95% 0.205 108);
  ...
  --source-color-name-source: oklch(95% 0.204 107);
}
...

// Source Color Name
$source-color-name-stop-name: var(--source-color-name-stop-name);
...
$source-color-name-source: var(--source-color-name-source);


:root {
  &[data-theme="color-mode-name"] {
    @include color-mode-name;
  }
  ...
}

.color-mode-name {
  @include color-mode-name;
}
```
{% endcode %}
{% endtab %}

{% tab title="Less・/pro" %}
{% hint style="danger" %}
Exporting Less variables is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

You can export every color shade/tint to a **Less** file on your computer. The color modes can be applied via the `:root` or a specific class selector. Learn more about **Less** variables on the [official documentation](https://lesscss.org/features/#variables-feature).

{% hint style="info" %}
Values are written in [`OKLCH`](../glossary.md#oklch) by default. You can switch them to [`LCH`](../glossary.md#lch), [`RGB`](../glossary.md#rgb), `HEX`, or [`HSL`](../glossary.md#hsl) values.
{% endhint %}

The export file follows this model:

{% code overflow="wrap" %}
```less
// Color Mode Name
.color-mode-name() {
  // Source Color Name
  @source-color-name-stop-name: oklch(95% 0.205 108);
  ...
  @source-color-name-source: oklch(95% 0.204 107);

  // ...
  ...
}
...

:root {
  &[data-theme="color-mode-name"] {
    .color-mode-name();
  }
  ...
}

.color-mode-name {
  .color-mode-name();
}
...
```
{% endcode %}
{% endtab %}
{% endtabs %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Export for Tailwind (JS, CSS)

{% hint style="danger" %}
Exporting for Tailwind v3 and v4 is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

{% tabs %}
{% tab title="Tailwind v3" %}
You can export every color shade/tint to a config file (**JS**) for **Tailwind v3** on your computer. Learn more about setting a theme with [Tailwind 3](https://v3.tailwindcss.com/docs/theme).&#x20;

The export file follows this model:

<pre class="language-javascript" data-overflow="wrap"><code class="lang-javascript"><strong>/** @type {import('tailwindcss').Config} */
</strong>
<strong>module.exports = {
</strong>  "theme": {
    "colors": {
      "sourceColorName": {
        "colorModeName": {
          "stopName": "#fffa11",
          ...
          "source": "#fff700"
        },
        ...
      },
      ...
    }
  }
}
</code></pre>
{% endtab %}

{% tab title="Tailwind v4" %}
You can export every color shade/tint to a config file (**CSS**) for **Tailwind v4** on your computer. Learn more about setting a theme with [Tailwind v4](https://tailwindcss.com/docs/theme).&#x20;

{% hint style="info" %}
Values are written in [`OKLCH`](../glossary.md#oklch) by default, the color space Tailwind v4 uses for its own palette. You can switch them to `HEX` values. The variable names stay the same in both cases, so you no longer need to go through the CSS export and rename the variables to get OKLCH in your theme.
{% endhint %}

The export file follows this model:

{% code overflow="wrap" %}
```css
@import "tailwindcss";

@theme {
  --color-*: initial;

  /* Color Mode Name - Source Color Name */
  --color-color-mode-name-source-color-name-source: oklch(95% 0.204 107);
  ...
  --color-color-mode-name-source-color-name-stop-name: oklch(95% 0.205 108);

  /* ... */
  ...
}

```
{% endcode %}
{% endtab %}
{% endtabs %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Export for Apple apps (Swift)

{% hint style="danger" %}
Exporting for Apple apps is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

You can export every color shade/tint to a Swift file on your computer, depending on the framework you use for building UI in your Xcode project. Learn more about Color Structure on the [Apple Developer Documentation](https://developer.apple.com/documentation/swiftui/color).

The export file follows this model:

{% tabs %}
{% tab title="SwiftUI" %}
<pre class="language-swift"><code class="lang-swift">import SwiftUI

<strong>public extension Color {
</strong>  static let Token = Color.TokenColor() 
  struct TokenColor {
    // modeName - sourceColorName
    public let ColorModeNameSourceColorNameStopName = Color(red: 0.133, green: 0.329, blue: 0.961)
    ...
  }
}
</code></pre>
{% endtab %}

{% tab title="UIKit" %}
{% hint style="warning" %}
The UIKit colors now live in `UIColor.Token` — `UIColor.Token.<Color><Stop>`, or `UIColor.Token.<ColorMode>.<Color><Stop>` with several color modes — inside an `extension UIColor`, like `Color.Token` in the SwiftUI export. The former top-level `struct Color` hid SwiftUI's `Color` in any module that also imported SwiftUI. If your code uses an earlier export, replace `Color.` with `UIColor.Token.` in its references. Every color also carries an `alpha:` value now, as `UIColor` requires it.
{% endhint %}

<pre class="language-swift" data-overflow="wrap"><code class="lang-swift">import UIKit

<strong>extension UIColor {
</strong>  struct Token {
    struct ColorModeName {
      // sourceColorName
      static let SourceColorNameStopName = UIColor(red: 0.133, green: 0.329, blue: 0.961, alpha: 1)
      ...
    }
  }
}
</code></pre>
{% endtab %}
{% endtabs %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Export for Android apps (KT and XML)

{% hint style="danger" %}
Exporting for Android apps is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

You can export every color shade/tint to Kotlin or an XML file on your computer, depending on how you want to develop your Android project. Learn more about [App Resources](https://developer.android.com/guide/topics/resources/providing-resources) and [Jetpack Compose](https://developer.android.com/jetpack/compose) on the Android Developer Documentation.

The export file follows this model:

{% tabs %}
{% tab title="Compose" %}
```kotlin
import androidx.compose.ui.graphics.Color

// colorModeName - sourceColorName
val colorModeName_sourceColorName_stopName = Color(0XFF1D3A3E)
...
```
{% endtab %}

{% tab title="Resources" %}
```xml
<?xml version="1.0" encoding="utf-8"?>
<resources>
  <!--modeName - sourceColorName-->
  <color name="colorModeName_sourceColorName_stopName">#2254f5</color>
  ...
</resources>
```
{% endtab %}
{% endtabs %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Export the LCH as spreadsheets (CSV)

{% hint style="danger" %}
Exporting as spreadsheets is only available in the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

You can export every color shade/tint to CSV files on your computer.

The export file follows this model (the files are compressed into a zip):

{% code overflow="wrap" %}
```csv
SourceColorName,Lightness,Chroma,Hue
stopName,43,94,297
10,24,64,297
9,32,80,297
8,40,90,297
7,47,92,297
6,54,79,295
5,61,65,295
4,70,51,296
3,78,36,297
2,87,22,299
1,95,7,30
```
{% endcode %}
{% endstep %}
{% endstepper %}
