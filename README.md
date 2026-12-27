# Pixel Winter ❄️

A pixel-art winter night for Claude Code: falling snow, a drifting aurora, a tiny village with glowing windows, a snowman and a fox. Message boxes are see-through, so the scene stays in view.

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

In the desktop app: click **+** next to the prompt box, then **Plugins**, **Add marketplace** with `LuxNdNyx/pixel-winter`, then **Add plugin**.

## Change it

Colors, text size and message boxes are in `hooks/register.tsx`. The scene is one SVG in `hooks/scene.ts`.

## License

[MIT](LICENSE), except `hooks/make-colors.js` and `hooks/make-colors.d.ts`, which are helper files copied unchanged from Claude Code.
