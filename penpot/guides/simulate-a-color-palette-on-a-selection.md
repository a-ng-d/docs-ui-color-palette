---
description: >-
  Learn how to preview your color palette on your own designs by replacing the
  colors of the selected layers with the closest ones from the palette.
icon: wand-magic-sparkles
---

# Simulate a color palette on a selection

{% hint style="info" %}
Simulating a color palette on a selection is a <mark style="color:yellow;">`/pro`</mark> feature. On the <mark style="color:yellow;">`/basic`</mark> plan, it's paid with your monthly credits — 2 cdts per layer whose color actually changes; an empty selection or unchanged layers cost nothing. See [Understanding free and Pro](https://docs.ui-color-palette.com/introduction/free-and-pro#usage-credits-on-the-free-plan).
{% endhint %}

{% stepper %}
{% step %}
## <i class="fa-lock">:lock:</i> Simulate the palette on a selection

Select one or more layers on the canvas, open the palette, then click the `Simulate on selection` button. Every color of the selection is replaced, in place, by the closest color of the palette, so you can see how the palette behaves on your own design before committing to it.

When the plugin window is too narrow to display the button, the action is the first entry of the `…` menu.

{% hint style="warning" %}
The simulation edits your layers directly, nothing is duplicated. Use the undo shortcut to revert it, or run it on a duplicate of your design if you want to keep the original.
{% endhint %}

If nothing is selected, a warning invites you to select at least one layer.
{% endstep %}

{% step %}
## How the closest color is picked

For each color, the plugin first looks for the palette color whose hue is the closest, then picks, within it, the shade/tint whose lightness is the closest.

Colors without a real hue — white, grays and black — are matched with the most neutral color of the palette, so a white background does not turn pink.

If the palette has `Color modes`, the first one is used as the reference.
{% endstep %}

{% step %}
## What is replaced on Penpot

* the solid fills and strokes of every shape, including text;
* the colors of every stop of a gradient, in fills and strokes;
* the colors of the shadows.

Colors that come from a library color are replaced and detached from it. A color applied through a design token is overwritten by the simulated color. Images are left untouched.

Hidden and locked layers, and everything they contain, are left untouched.

{% hint style="info" %}
A text that mixes several colors is processed character by character, so the simulation can take a little longer on very long texts.
{% endhint %}
{% endstep %}
{% endstepper %}
