---
description: >-
  Learn how to create comprehensive documentation of your color palette (or
  primitives) accessible from your document.
icon: file-lines
---

# Generate a color palette documentation

{% hint style="info" %}
Generating and updating the palette documentation are <mark style="color:yellow;">`/pro`</mark> features. On the <mark style="color:yellow;">`/basic`</mark> plan, they're paid with your monthly credits, per source color and color mode laid out: 4 cdts for a simple palette, 6 for a detailed palette, and 8 for a color sheet — an update costs the same as its document type. Restoring a palette from a document stays <mark style="color:yellow;">`/pro`</mark> only. See [Understanding free and Pro](https://docs.ui-color-palette.com/introduction/free-and-pro#usage-credits-on-the-free-plan).
{% endhint %}

{% stepper %}
{% step %}
## <i class="fa-lock">:lock:</i> Generate a document of the palette

Once the palette is finished, you can generate complete documentation of every shade and tint. Click the <i class="fa-ellipsis">:ellipsis:</i> icon in the bottom bar, then select `Generate a document` to access the available document types.

{% hint style="info" %}
As many documents as color modes will be generated.
{% endhint %}

{% hint style="info" %}
Generation may be slow depending on the complexity of the color palette (this is more noticeable on Penpot and Sketch). Feel free to take a break and grab a coffee after clicking the button to generate.
{% endhint %}

You have 3 types of documents:

* `Palette with properties` displays a palette composed of shades/tints with a few related metadata:
  * The color shade/tint name (according to the chosen lightness scale preset)
  * The `hexadecimal code`
  * The selected `Color space` values
  * The [`WCAG 2.1`](../glossary.md#wcag-2.1) contrast score with a recommendation
  * The [`APCA`](../glossary.md#apca) contrast score with a recommendation
* `Palette` displays every shade/tint without any metadata
* `Color sheet` displays a sheet composed of shade/tint with the full related metadata:
  * The color shade/tint name (according to the chosen lightness scale preset)
  * The color shade/tint description
  * The `hexadecimal code`
  * The selected `Color space` values
  * The [`WCAG 2.1`](../glossary.md#wcag-2.1) contrast score with a recommendation
  * The [`APCA`](../glossary.md#apca) contrast score with a recommendation and every minimum font size according to the weight

The palette is instantly created close to your view.

{% hint style="danger" %}
Avoid editing the palette directly on the document canvas. The frame/board/artboard named "\_colors﹒do not edit any layer" is by default locked to avoid any updates by hand.
{% endhint %}

{% hint style="info" %}
The palette will be named as referred:

`paletteName`・`paletteColorMode`・`presetName`・`colorSpace`
{% endhint %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Update a document if the palette has been too

Once you update your palette, click the <i class="fa-ellipsis">:ellipsis:</i> icon in the bottom bar, then `Push updates to the document`. The document will receive the updated metadata, shades, and tints.

{% hint style="info" %}
Each time you update, each time you store an updated backup.
{% endhint %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Open a palette from a select document

When a document is selected on the canvas and recognized as a "UI Color Palette", the controller allows you to access the related palette by clicking the `Open document` button.

{% hint style="info" %}
Keep in mind, this is a shortcut because a document is an instance of the palette. It works like the component flow model (master-instance) of your design tool.
{% endhint %}
{% endstep %}

{% step %}
## <i class="fa-lock">:lock:</i> Restore a palette

When a document is selected on the canvas and recognized as a "UI Color Palette", but the `Local Master` palette has not been found on the current page, you can store the palette from a backup stored in the document by clicking the `Restore palette` button.
{% endstep %}
{% endstepper %}
