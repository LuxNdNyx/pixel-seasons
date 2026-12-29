import type { EngineInterface, Register, ThemeSetArgs, ThemeSound } from 'claude-code'

import { makeColors } from './make-colors.js'
import { AUTUMN } from './autumn'
import { NEW_YEAR } from './new-year'
import { SCENE } from './scene'
import { SPRING } from './spring'
import { SUMMER } from './summer'

const winter = makeColors({
  label: 'Pixel winter',
  only: 'dark',
  roles: { accent: '#7cc4ff', danger: '#f0717a', success: '#7fcf9a', warning: '#ffcf6b', pro: '#b7a3f5' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#0e1530',
        'surface-1': '#141d3d',
        'surface-2': '#1a2548',
        'surface-3': '#1f2b51',
        'text-primary': '#f3f9ff',
        'text-secondary': '#c9dcf2',
        'text-muted': '#a3b8da',
      },
    },
  },
})

const spring = makeColors({
  label: 'Pixel spring',
  only: 'dark',
  roles: { accent: '#ff9dc0', danger: '#ff7f7a', success: '#8fd18a', warning: '#ffd27a', pro: '#c9a6ff' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#1f1735',
        'surface-1': '#281e42',
        'surface-2': '#31264e',
        'surface-3': '#382c58',
        'text-primary': '#fff5f8',
        'text-secondary': '#ecd6e4',
        'text-muted': '#d3bbd6',
      },
    },
  },
})

const summer = makeColors({
  label: 'Pixel summer',
  only: 'dark',
  roles: { accent: '#6fd3c4', danger: '#ff8a70', success: '#a5d17a', warning: '#ffcf6b', pro: '#c3b0f0' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#0f2233',
        'surface-1': '#152b3f',
        'surface-2': '#1b354a',
        'surface-3': '#203b51',
        'text-primary': '#fff8e6',
        'text-secondary': '#e8dfc6',
        'text-muted': '#c3ccb6',
      },
    },
  },
})

const autumn = makeColors({
  label: 'Pixel autumn',
  only: 'dark',
  roles: { accent: '#f5a04a', danger: '#ff7d68', success: '#b3c26a', warning: '#ffd27a', pro: '#d3a8e0' },
  dark: {
    gray: {
      anchors: {
        'surface-0': '#271c28',
        'surface-1': '#312431',
        'surface-2': '#3c2d39',
        'surface-3': '#44333f',
        'text-primary': '#fff6e8',
        'text-secondary': '#efdcc8',
        'text-muted': '#d6bfac',
      },
    },
  },
})

const problems = [...winter.problems, ...spring.problems, ...summer.problems, ...autumn.problems]

// See-through and borderless, so the scene shows behind the words.
const block = { radius: 0, borderWidth: 0, paddingX: 10, paddingY: 6, shadow: 'none' } as const

type SceneName = 'pixel-winter' | 'pixel-new-year' | 'pixel-spring' | 'pixel-summer' | 'pixel-autumn'

const SCENES: Record<SceneName, { source: string; alt: string }> = {
  'pixel-winter': {
    source: SCENE,
    alt: 'A pixel-art winter night: snow falling on a small village by a frozen lake, two foxes out for a walk',
  },
  'pixel-new-year': {
    source: NEW_YEAR,
    alt: 'A pixel-art New Year night: slow fireworks over a snowy village, a fox family watching by the frozen lake',
  },
  'pixel-spring': {
    source: SPRING,
    alt: 'A pixel-art spring dawn: cherry trees in bloom around a village, ducklings on the lake and a fox kit chasing a butterfly',
  },
  'pixel-summer': {
    source: SUMMER,
    alt: 'A pixel-art summer dusk: fireflies over a village and a small beach, a leggy young fox leaping after one',
  },
  'pixel-autumn': {
    source: AUTUMN,
    alt: 'A pixel-art autumn afternoon: falling leaves, a scarecrow and pumpkins, and two foxes looking at each other across the lake',
  },
}

// What a person may type after /season, and the scene it means.
const PICKS: Record<string, SceneName> = {
  winter: 'pixel-winter',
  'new-year': 'pixel-new-year',
  newyear: 'pixel-new-year',
  spring: 'pixel-spring',
  summer: 'pixel-summer',
  autumn: 'pixel-autumn',
  fall: 'pixel-autumn',
}
const CHOICES = 'winter, new-year, spring, summer, autumn, auto to follow the calendar, or off'
const nameOf = (scene: SceneName) => (scene === 'pixel-new-year' ? 'New Year' : scene.slice('pixel-'.length))

/** New Year runs from December 31 to January 3, spring from March to May, summer from June to August, autumn from September to November. */
function sceneFor(day: Date): SceneName {
  const month = day.getMonth()
  const date = day.getDate()
  if ((month === 11 && date === 31) || (month === 0 && date <= 3)) return 'pixel-new-year'
  if (month >= 2 && month <= 4) return 'pixel-spring'
  if (month >= 5 && month <= 7) return 'pixel-summer'
  return month >= 8 && month <= 10 ? 'pixel-autumn' : 'pixel-winter'
}

/** One look per palette: the shapes and type stay, the colors follow the season. */
function look(colors: ThemeSetArgs['colors'], ink: { words: string; tool: string; heading: string; mine: string; yours: string }): ThemeSetArgs {
  return {
    colors,
    overrideColorScheme: 'dark',
    style: {
      Text: { fontFamily: ['mono'], fontSize: 14, lineHeight: 21 },
      Heading: { fontFamily: ['mono'], fontWeight: 'bold', fontSize: 15, lineHeight: 22, color: ink.heading },
      UserMessage: { ...block, color: ink.words, backgroundColor: ink.yours },
      AssistantMessage: { ...block, color: ink.words, backgroundColor: ink.mine },
      ToolUse: { color: ink.tool, fontFamily: ['mono'], backgroundColor: ink.mine, radius: 0 },
    },
  }
}

const COLD = look(winter.theme, { words: '#f3f9ff', tool: '#c9dcf2', heading: '#ffcf6b', mine: '#0b102699', yours: '#7a2f3ab3' })
const BLOOM = look(spring.theme, { words: '#fff5f8', tool: '#ecd6e4', heading: '#ffd27a', mine: '#1a1230a6', yours: '#8a3463b8' })

const DUSK = look(summer.theme, { words: '#fff8e6', tool: '#e8dfc6', heading: '#ffcf6b', mine: '#0b1c2ca6', yours: '#8a4a28c0' })
const HARVEST = look(autumn.theme, { words: '#fff6e8', tool: '#efdcc8', heading: '#ffd27a', mine: '#24182aa8', yours: '#8c3f26c0' })

// A fireside in the snow. Silent until the person turns the theme's sound on.
const SOUND: ThemeSound = {
  ambience: {
    reverb: 0.3,
    layers: [
      { wave: 'brown', drone: true, gain: 0.16, filter: { type: 'lowpass', hz: 260, to: 520 }, tremolo: { hz: 0.07, depth: 0.5 } },
      { wave: 'crackle', drone: true, gain: 0.1, pan: -0.35, filter: { type: 'lowpass', hz: 3200 } },
      { wave: 'bell', notes: ['D5', 'A5', 'B5', 'E6'], scatter: 0.05, gain: 0.05, pan: 0.4, release: 3 },
    ],
  },
  cues: {
    send: { layers: [{ wave: 'pink', gain: 0.18, attack: 0.01, release: 0.12, filter: { type: 'bandpass', hz: 1400 } }] },
    done: { reverb: 0.4, layers: [{ wave: 'bell', notes: ['D5', 'A5', 'D6'], step: 0.14, gain: 0.2, release: 1.6 }] },
    click: { reverb: 0.4, layers: [{ wave: 'bell', notes: ['D5', 'E5', 'F#5', 'A5', 'B5', 'D6', 'E6'], gain: 0.16, release: 1.4 }] },
  },
}

// Spring: a stream, a breeze and a few birds.
const BIRDSONG: ThemeSound = {
  ambience: {
    reverb: 0.35,
    layers: [
      { wave: 'pink', drone: true, gain: 0.07, pan: 0.2, filter: { type: 'bandpass', hz: 900, to: 1500 } },
      { wave: 'brown', drone: true, gain: 0.08, filter: { type: 'lowpass', hz: 420 }, tremolo: { hz: 0.08, depth: 0.5 } },
      { wave: 'sine', notes: [2600, 3100, 3500, 2900], scatter: 0.22, glide: 5, gain: 0.05, pan: -0.5, attack: 0.01, release: 0.14 },
      { wave: 'sine', notes: [2100, 2400], scatter: 0.12, glide: -4, gain: 0.045, pan: 0.5, attack: 0.01, release: 0.22 },
    ],
  },
  cues: SOUND.cues,
}

// Summer: crickets, water against the jetty and now and then a frog.
const CRICKETS: ThemeSound = {
  ambience: {
    reverb: 0.25,
    layers: [
      { wave: 'brown', drone: true, gain: 0.1, pan: 0.2, filter: { type: 'lowpass', hz: 380 }, tremolo: { hz: 0.14, depth: 0.6 } },
      { wave: 'sine', notes: [4100, 4350], scatter: 0.9, gain: 0.025, pan: -0.5, attack: 0.03, release: 0.4, tremolo: { hz: 24, depth: 1 } },
      { wave: 'sine', notes: [3700, 3900], scatter: 0.5, gain: 0.02, pan: 0.6, attack: 0.03, release: 0.5, tremolo: { hz: 19, depth: 1 } },
      { wave: 'triangle', notes: [165, 185], scatter: 0.05, glide: 3, gain: 0.05, pan: 0.3, attack: 0.02, release: 0.2, tremolo: { hz: 28, depth: 0.8 } },
    ],
  },
  cues: SOUND.cues,
}

// Autumn: wind in dry leaves, a crackling hearth and geese far off.
const RUSTLE: ThemeSound = {
  ambience: {
    reverb: 0.35,
    layers: [
      { wave: 'pink', drone: true, gain: 0.08, pan: -0.2, filter: { type: 'bandpass', hz: 1800, to: 2600 }, tremolo: { hz: 0.11, depth: 0.8 } },
      { wave: 'brown', drone: true, gain: 0.12, filter: { type: 'lowpass', hz: 340 }, tremolo: { hz: 0.06, depth: 0.5 } },
      { wave: 'crackle', drone: true, gain: 0.07, pan: 0.35, filter: { type: 'lowpass', hz: 2800 } },
      { wave: 'triangle', notes: [392, 440, 415], scatter: 0.06, glide: -3, gain: 0.03, pan: 0.5, attack: 0.04, release: 0.3 },
    ],
  },
  cues: SOUND.cues,
}

// `tint` is the season's dark: it goes behind words the message boxes don't cover.
const WEAR: Record<SceneName, { look: ThemeSetArgs; sound: ThemeSound; tint: string }> = {
  'pixel-winter': { look: COLD, sound: SOUND, tint: '#0b1026' },
  'pixel-new-year': { look: COLD, sound: SOUND, tint: '#0b1026' },
  'pixel-spring': { look: BLOOM, sound: BIRDSONG, tint: '#1a1230' },
  'pixel-summer': { look: DUSK, sound: CRICKETS, tint: '#0b1c2c' },
  'pixel-autumn': { look: HARVEST, sound: RUSTLE, tint: '#24182a' },
}

// How much of the tint lies over the scene behind the app's own panels: 0 is clear, 1 hides it. No blur, so the pixels stay crisp.
const GLASS = 0.6

let worn: SceneName | undefined

/** What /season last chose, kept for every chat: a scene, 'off', or undefined while the calendar chooses. */
async function picked($: EngineInterface): Promise<SceneName | 'off' | undefined> {
  const kept = await $.store.get('season').catch(() => undefined)
  if (kept === 'off') return 'off'
  return typeof kept === 'string' && Object.hasOwn(SCENES, kept) ? (kept as SceneName) : undefined
}

/** Takes the look off. The app keeps the last palette it was given, in every chat, until it is told to clear it. */
async function takeOff($: EngineInterface): Promise<void> {
  worn = undefined
  await $.theme.clear()
}

/** Puts on the picked scene, or today's, unless it is already on. Resolves why it isn't drawn, if so. */
async function dress($: EngineInterface): Promise<string | undefined> {
  const kept = await picked($)
  if (kept === 'off') {
    // Clear only a look this chat put on: another mod's theme may stand here.
    if (worn !== undefined) await takeOff($)
    return undefined
  }
  const scene = kept ?? sceneFor(new Date(await $.clock.now()))
  if (scene === worn) return undefined
  worn = scene
  const { look: colors, sound, tint } = WEAR[scene]
  const args: ThemeSetArgs = { ...colors, backdrop: { scene, glass: { blur: 0, tint, opacity: GLASS } } }
  // A build that takes no sound refuses the whole set, so try again without it.
  const set = await $.theme.set({ ...args, sound }).catch(() => $.theme.set(args))
  // A theme with a request id is kept for an app that is still connecting, as at the start of a chat: nothing is wrong.
  return set.isDrawn || set.requestId !== undefined ? undefined : set.reason
}

/** Answers /season: switches and remembers, or says what is on. */
async function season($: EngineInterface, typed: string): Promise<string> {
  const word = typed.trim().toLowerCase().replace(/\s+/g, '-')
  if (word === '') {
    const kept = await picked($)
    if (kept === 'off') return `Pixel Seasons is off. Choose ${CHOICES}.`
    const scene = kept ?? sceneFor(new Date(await $.clock.now()))
    return `Showing ${nameOf(scene)}${kept === undefined ? ', following the calendar' : ', picked with /season'}. Choose ${CHOICES}.`
  }
  if (word === 'off') {
    const isSaved = await $.store.set('season', 'off').then(() => true, () => false)
    await takeOff($)
    return isSaved ? 'Pixel Seasons is off. Use /season auto to bring it back.' : "Pixel Seasons is off in this chat, but that couldn't be saved for the others."
  }
  const isAuto = word === 'auto'
  if (!isAuto && !Object.hasOwn(PICKS, word)) return `There is no "${typed.trim()}" season. Choose ${CHOICES}.`
  const isKept = await (isAuto ? $.store.delete('season') : $.store.set('season', PICKS[word])).then(() => true, () => false)
  if (!isKept) return "Your pick couldn't be saved, so nothing changed. Try again in a moment."
  const reason = await dress($)
  const now = isAuto ? `Following the calendar again: ${nameOf(sceneFor(new Date(await $.clock.now())))}.` : `Switched to ${nameOf(PICKS[word]!)}. Use /season auto to follow the calendar again.`
  return reason === undefined ? now : `${now} It isn't drawn here: ${reason}`
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))
    if (unpainted !== undefined) $.ui.toast(unpainted)
    await dress($)
    // The scene matters more than the command, so a refused name stops nothing.
    await $.command
      .register({
        name: 'season',
        description: 'Pick the Pixel Seasons scene, follow the calendar, or turn it off',
        argumentHint: '[winter|new-year|spring|summer|autumn|auto|off]',
        immediate: true,
      })
      .catch(() => undefined)
    return next(e)
  })

  on('command.run', { command: 'season' }, async ($, e) => ({ text: await season($, e.args), isTextDisplayOnly: true }))

  // A chat left open past midnight, or while another one picks a season, changes with its next message.
  on('prompt.submit', async ($, e, next) => {
    await dress($)
    return next(e)
  })

  // What a slash command prints has no box of its own, so it gets one like the messages have.
  on('ui.render', { component: 'CommandOutput' }, async ($, e, next) => {
    if ((e.surface !== 'desktop' && e.surface !== 'mobile') || worn === undefined) return next(e)
    const { Box } = $.ui.resolve(e)
    return (
      <Box backgroundColor={`${WEAR[worn].tint}b3`} paddingX={1}>
        {await next(e)}
      </Box>
    )
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') return next(e)
    const scene = SCENES[e.props.scene as SceneName]
    if (scene === undefined) return next(e)
    const { Svg } = $.ui.resolve(e)
    return <Svg source={scene.source} alt={scene.alt} isInteractive />
  })
}
