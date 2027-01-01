import { BAKUGAN } from '../data/bakugan'
import type { ElementId } from '../data/elements'
import { devView } from '../profile/devView'
import { currentSeason, seasonOfBakugan } from './current'

/**
 * The launch Bakugan: two of each attribute, there from the start. A new player starts with one of them (STARTERS); the
 * others are bought or earned. Every other Bakugan comes with a season.
 */
export const LAUNCH = [
  ...['embral', 'kilnar', 'tidevane', 'thalgrim', 'cragmaul', 'gurzhan'],
  ...['aeryx', 'yelvorn', 'scarion', 'kaolith', 'noxaris', 'vesperoth'],
]

/**
 * What a new player starts with: one of their attribute. None is stronger than another (see
 * data/balance.ts), and the opponents they meet stand at the same G-Power.
 */
export const STARTERS: Record<ElementId, string> = {
  pyrus: 'embral',
  aquos: 'tidevane',
  subterra: 'cragmaul',
  ventus: 'yelvorn',
  haos: 'scarion',
  darkus: 'vesperoth',
}

/** What the owner's browser (devView) gives its profiles, every card unlocked, so the owner can try them out: all of them. */
export const OWNER_GIFTS = BAKUGAN.map((b) => b.id)

/**
 * Whether players can see and get a Bakugan: the launch ones always, a season's from the day that season
 * begins. Bakugan not given a season yet stay hidden.
 */
export const isReleased = (id: string, now = Date.now()) => {
  if (LAUNCH.includes(id)) return true
  const s = seasonOfBakugan(id)
  return !!s && s.season <= currentSeason(now).id
}

/** The Bakugan players can see and get now. */
export const released = () => BAKUGAN.filter((b) => isReleased(b.id))

/** What the showroom and the encyclopedia show: every Bakugan in the owner's own browser, else the released ones. */
export const viewable = () => (devView() ? BAKUGAN : released())
