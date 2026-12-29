# Pixel Winter ❄️

![A pixel-art village by a frozen lake at night, with snowy mountains, an aurora and a fox](art/preview.jpg)

A pixel-art winter night for Claude Code: a small village by a frozen lake, snowy mountains, a shimmering aurora and falling snow. Look for the fox, the rabbit and the shooting star. Message boxes are see-through, so the scene stays in view.

It has optional sounds too: a crackling fire, soft wind and faint bells. They stay silent until you press the speaker in the session's title bar.

The theme draws in the Claude desktop and mobile apps, not in the terminal, and always uses dark mode.

## Install

At the prompt of a terminal session:

```
/plugin install pixel-winter --marketplace LuxNdNyx/pixel-winter
```

From a shell:

```
claude plugin install pixel-winter --marketplace LuxNdNyx/pixel-winter
```

If your version doesn't know `--marketplace`, use two steps:

```
claude plugin marketplace add LuxNdNyx/pixel-winter
claude plugin install pixel-winter@pixel-winter
```

In the desktop app: click **+** next to the prompt box, then **Plugins**, **Add marketplace** with `LuxNdNyx/pixel-winter`, then **Add plugin**.

## Change it

Colors, text size and message boxes are in `hooks/register.tsx`. The scene is painted by `art/scene.py`, which writes `art/scene.svg`; `hooks/scene.ts` holds that SVG as a string.

## License

[MIT](LICENSE), except `hooks/make-colors.js` and `hooks/make-colors.d.ts`, which are helper files copied unchanged from Claude Code.
