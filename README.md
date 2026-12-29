# Pixel Seasons 🦊

![A pixel-art village by a frozen lake at night, with snowy mountains, an aurora and two foxes](art/preview.jpg)

A pixel-art village for Claude Code that changes with the season. In winter there are snowy mountains, a shimmering aurora and falling snow. Look for the foxes, the rabbit and the shooting star. Message boxes are see-through, so the scene stays in view.

The seasons tell one story: a fox kit in spring grows up over the summer, meets someone in autumn, walks home with them in winter and has a family by New Year. Then it starts again.

It has optional sounds too: a crackling fire, soft wind and faint bells. They stay silent until you press the speaker in the session's title bar.

## Pick a season

The scene follows the calendar by itself. To choose one, type:

- `/season spring` (or `summer`, `autumn`, `winter`, `new-year`) to switch
- `/season` to see which scene is on
- `/season auto` to follow the calendar again
- `/season off` to turn the theme off

Your pick is remembered in every chat until you change it.

Before you disable or uninstall the theme, type `/season off`. The app can keep a theme's colors after the plugin is gone, and this tells it to clear them.

## New Year

![Golden fireworks over the same village, with a fox family by the lake](art/new-year.jpg)

From December 31 to January 3 the village celebrates: slow fireworks glint on the frozen lake, and the foxes have a family.

## Spring

![The same village at dawn, with cherry trees in bloom, ducklings on the lake and a fox kit](art/spring.jpg)

From March to May the snow melts and the cherry trees bloom. A fox kit chases a butterfly, ducklings cross the lake, and the app's colors turn plum and pink. The optional sounds become a stream and birdsong.

## Summer

![The same village at dusk, with fireflies, a small beach and a leggy young fox](art/summer.jpg)

From June to August the sun sets behind the mountains and fireflies come out. The kit has grown into a leggy teenager that leaps after one and misses. The app's colors turn deep teal, and the optional sounds become crickets and quiet water.

## Autumn

![The same village at golden hour, with red maples, pumpkins, a scarecrow and two foxes](art/autumn.jpg)

From September to November the leaves come down and the geese fly south. The fox is fully grown, and a second fox looks back from across the lake. The app's colors turn warm plum and amber, and the optional sounds become wind in dry leaves and a crackling hearth.

## Where it shows

The theme draws in the Claude desktop and mobile apps, not in the terminal, and always uses dark mode.

## Install

At the prompt of a terminal session:

```
/plugin install pixel-seasons --marketplace LuxNdNyx/pixel-seasons
```

From a shell:

```
claude plugin install pixel-seasons --marketplace LuxNdNyx/pixel-seasons
```

If your version doesn't know `--marketplace`, use two steps:

```
claude plugin marketplace add LuxNdNyx/pixel-seasons
claude plugin install pixel-seasons@pixel-seasons
```

In the desktop app: click **+** next to the prompt box, then **Plugins**, **Add marketplace** with `LuxNdNyx/pixel-seasons`, then **Add plugin**.

### If you had Pixel Winter

This theme used to be called `pixel-winter`. Remove the old one, then install the new one as above:

```
claude plugin uninstall pixel-winter@pixel-winter
claude plugin marketplace remove pixel-winter
```

## Change it

Colors, text size and message boxes are in `hooks/register.tsx`. If the panels hide too much of the scene, or too little, change `GLASS` there. The scenes are painted by `art/scene.py`: run it alone for winter, or with `new-year`, `spring`, `summer` or `autumn`. It writes an SVG, which the matching file in `hooks/` holds as a string.

## License

[MIT](LICENSE), except `hooks/make-colors.js` and `hooks/make-colors.d.ts`, which are helper files copied unchanged from Claude Code.
