import type { EngineInterface, Register, ThemeSetArgs, ThemeSound } from 'claude-code'

import { makeColors } from './make-colors.js'
import { NEW_YEAR } from './new-year'
import { SCENE } from './scene'

const { theme, problems } = makeColors({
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

// See-through and borderless, so the scene shows behind the words.
const block = { radius: 0, borderWidth: 0, paddingX: 10, paddingY: 6, shadow: 'none' } as const

type SceneName = 'pixel-winter' | 'pixel-new-year'

const SCENES: Record<SceneName, { source: string; alt: string }> = {
  'pixel-winter': {
    source: SCENE,
    alt: 'A pixel-art winter night: snow falling on a small village by a frozen lake, a fox out for a walk',
  },
  'pixel-new-year': {
    source: NEW_YEAR,
    alt: 'A pixel-art New Year night: slow fireworks over a snowy village, a fox family watching by the frozen lake',
  },
}

// Name a scene here to see it on any day; null lets the date choose.
const PREVIEW: SceneName | null = null

/** New Year runs from December 31 to January 3. */
function sceneFor(day: Date): SceneName {
  const month = day.getMonth()
  const date = day.getDate()
  return (month === 11 && date === 31) || (month === 0 && date <= 3) ? 'pixel-new-year' : 'pixel-winter'
}

const LOOK: ThemeSetArgs = {
  colors: theme,
  overrideColorScheme: 'dark',
  style: {
    Text: { fontFamily: ['mono'], fontSize: 14, lineHeight: 21 },
    Heading: { fontFamily: ['mono'], fontWeight: 'bold', fontSize: 15, lineHeight: 22, color: '#ffcf6b' },
    UserMessage: { ...block, color: '#f3f9ff', backgroundColor: '#7a2f3ab3' },
    AssistantMessage: { ...block, color: '#f3f9ff', backgroundColor: '#0b102699' },
    ToolUse: { color: '#c9dcf2', fontFamily: ['mono'], backgroundColor: '#0b102699', radius: 0 },
  },
}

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

let worn: SceneName | undefined

/** Puts on the scene for today, unless it is already on. */
async function dress($: EngineInterface) {
  const scene = PREVIEW ?? sceneFor(new Date(await $.clock.now()))
  if (scene === worn) return
  worn = scene
  const look: ThemeSetArgs = { ...LOOK, backdrop: { scene, glass: false } }
  // A build that takes no sound refuses the whole set, so try again without it.
  const set = await $.theme.set({ ...look, sound: SOUND }).catch(() => $.theme.set(look))
  if (!set.isDrawn) $.ui.status(set.reason)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const unpainted = problems.find(line => line.startsWith("Desktop won't paint"))
    if (unpainted !== undefined) $.ui.toast(unpainted)
    await dress($)
    return next(e)
  })

  // A chat left open past midnight changes with its next message.
  on('prompt.submit', async ($, e, next) => {
    await dress($)
    return next(e)
  })

  on('ui.render', { component: 'Backdrop' }, ($, e, next) => {
    if (e.surface !== 'desktop' && e.surface !== 'mobile') return next(e)
    const scene = SCENES[e.props.scene as SceneName]
    if (scene === undefined) return next(e)
    const { Svg } = $.ui.resolve(e)
    return <Svg source={scene.source} alt={scene.alt} isInteractive />
  })
}
