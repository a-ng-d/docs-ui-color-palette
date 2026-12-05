---
description: >-
  Learn how to manage and save a palette, iterate, and create modes to divide
  the palette for specific needs (e.g., light, dark, protanomaly).
icon: sliders-up
---

# Manage a color palette

{% stepper %}
{% step %}
## Adjust the color scale

The slider allows you to change the `Lightness`, `Chroma`, and `Hue` in real-time. You can use the same keyboard shortcuts as the [creation](create-a-color-palette.md#set-the-scale).

The changes will be reflected in the `Preview`.

{% hint style="info" %}
An acknowledgment is appointed if the color shade/tint is close to the source color:

* `Closest to source` if the `Source colors` are not locked
* `Locked source colors` if the `Source colors` are locked
{% endhint %}

### Add or remove stops in the Custom preset

Click on the range to add a new stop. Select a stop, then press `Backspace ⌫` to remove it. The stops are renamed to keep a consistent order.

{% hint style="info" %}
Adding or removing only works in the `Custom` preset, up to 8 stops on the <mark style="color:yellow;">`/basic`</mark> plan and 24 on the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}
{% endstep %}

{% step %}
## Change the source colors

### Add or remove a color

Click on the <i class="fa-plus">:plus:</i> icon to add a new color to the `Source colors`. There is a <i class="fa-minus">:minus:</i> icon at each color to remove it definitively from the palette.

{% hint style="warning" %}
You can add up to 5 source colors on the <mark style="color:yellow;">`/basic`</mark> plan. Upgrade to <mark style="color:yellow;">`/pro`</mark> for unlimited source colors.
{% endhint %}

{% hint style="info" %}
The default name of a new color is `New UI Color`.
{% endhint %}

### Change a color's parameters

You can change in real-time the name of the color and its hexadecimal code (via the color picker or the text input).

{% hint style="danger" %}
Shifting the `Chroma` and the `Hue` of an individual color is only available on the <mark style="color:yellow;">`/pro`</mark> plan.
{% endhint %}

The `Chroma` range can also be shifted to adjust the saturation of the shades/tints' scale. If adjusted, the global `Chroma` of the palette cannot override this value. If reset, the global `Chroma` value is restored. The `Hue` range can also be shifted to adjust the hue of the shades/tints' scale and works the same way as the `Chroma`.

There are more advanced options (expand first by clicking the <i class="fa-ellipsis">:ellipsis:</i> icon):

* The [`LCH`](../glossary.md#lch) values, which might be changed directly to update the color
* The `Hue` range can also be shifted to adjust the hue of the shades/tints' scale (handy for the yellow colors)
* The `Alpha mode` makes the source color's scaling transparent instead of creating shades and tints. The contrast is determined by mixing the alpha color with the `Background color` you set (default is white `#FFF`). The lightness stops' values are used to set the alpha
* The description can help you organize the shades/tints and add semantic meaning

### Reorder the colors

You can reorder the colors list by dragging an item and dropping it above or below another.
{% endstep %}

{% step %}
## Create color modes

{% hint style="warning" %}
You can manage up to 2 color modes on the <mark style="color:yellow;">`/basic`</mark> plan. Upgrade to <mark style="color:yellow;">`/pro`</mark> for unlimited color modes.
{% endhint %}

{% hint style="info" %}
* The default color mode is named `None`
* The properties are hidden during the adjustment to provide exemplary performance in editing
{% endhint %}

### Add or remove a mode

Click on the <i class="fa-plus">:plus:</i> icon to add a new color in the `Color modes`. Each mode has a <i class="fa-minus">:minus:</i> icon to remove it definitively from the palette (but it can be redone on the canvas).

{% hint style="info" %}
The default name of a new color is `New UI Mode`.
{% endhint %}

{% hint style="warning" %}
On Figma specifically: you can create as many color modes as you need in the palette itself, but the more modes you manage, the more limits you might meet when syncing them to local variables, since Figma variable modes are capped per plan:

* In Figma Starter, you cannot add more than 1 variable mode
* In Figma Professional, you cannot add more than 10 variable modes
* In Figma Organization, you cannot add more than 20 variable modes
* In Figma Enterprise, variable modes are unlimited with extended collections

Learn more by consulting [Figma pricing](https://www.figma.com/pricing/). This limit is specific to Figma's variables system — see [Sync a color palette to the local library](sync-a-color-palette-to-the-local-library.md) and [Manage a color palette on Figma](https://docs.ui-color-palette.com/figma/guides/manage-a-color-palette).
{% endhint %}

### Change a mode's parameters

Select a previously created mode via the list at the top-right, and then you can change:

* Its `Lightness scale`
* Its `Vision simulation mode`
* Its `Dark foreground color`
* Its `Light foreground color`

These parameters are connected to the chosen mode. When you select a different mode, these parameters update to match the new mode.

In addition, in the `Colors modes`, you can change the following:

* Color mode name
* Document background color, used for the documents generated for this mode
* Color mode description (expand first by clicking the <i class="fa-ellipsis">:ellipsis:</i> icon)

### Reorder the modes

You can reorder the modes list by dragging an item and dropping it above or below another.
{% endstep %}

{% step %}
## Adjust colors and contrast

You can refer to the creation guide to learn how to adjust the [colors](create-a-color-palette.md#adjust-the-colors-configuration) and the [contrast](create-a-color-palette.md#adjust-the-contrast-configuration).

The changes will be reflected in the `Preview`.

{% hint style="info" %}
An acknowledgment is appointed if the color shade/tint is close to the source color:

* `Closest to source` if the `Source colors` are not locked
* `Locked source colors` if the `Source colors` are locked
{% endhint %}
{% endstep %}
{% endstepper %}
