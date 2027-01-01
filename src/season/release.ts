import { BAKUGAN } from '../data/bakugan'
import type { ElementId } from '../data/elements'
import { devView } from '../profile/devView'
import { currentSeason, seasonOfBakugan } from './current'

/**
 * The launch Bakugan: 4 of each attribute, there from the start, plus the game's own Bakugan (Embral, Tidevane,
 * Cragmaul, Aeryx, Scarion, Noxaris, Kilnar, Thalgrim, Gurzhan, Yelvorn, Kaolith, Vesperoth). A new player starts with one of
 * them (STARTERS); the others are bought or earned. Every other Bakugan comes with a season.
 */
export const LAUNCH = [
  ...['saurus', 'dragonoid', 'falconeer', 'rubanoid', 'embral', 'kilnar'],
  ...['robotallion', 'preyas', 'preyas-diablo', 'sirenoid', 'tidevane', 'thalgrim'],
  ...['baliton', 'gorem', 'cycloid', 'manion', 'cragmaul', 'gurzhan'],
  ...['monarus', 'skyress', 'harpus', 'ravenoid', 'aeryx', 'yelvorn'],
  ...['tigrerra', 'tentaclear', 'pegatrix', 'laserman', 'scarion', 'kaolith'],
  ...['fear-ripper', 'hydranoid', 'hades', 'howlkor', 'noxaris', 'vesperoth'],
]

/**
 * What a new player starts with: one of the game's own of their attribute. None is stronger than another (see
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

/**
 * The game owner's own Bakugan: never released to players; the owner's browser (devView) shows them and gives
 * them to its profiles with every card unlocked.
 */
export const OWNER_ONLY = ['dharak']

/**
 * What the owner's browser (devView) gives its profiles, every card unlocked, so the owner can try them out: the
 * owner-only Bakugan and the game's own (the launch twelve and the twelve of Season 1), which players buy or earn.
 */
export const OWNER_GIFTS = [
  ...OWNER_ONLY,
  ...['embral', 'tidevane', 'cragmaul', 'aeryx', 'scarion', 'noxaris'],
  ...['kilnar', 'thalgrim', 'gurzhan', 'yelvorn', 'kaolith', 'vesperoth'],
  ...['fanarix', 'vitrok', 'nilugor', 'velmeris', 'pangrell', 'sahrakesh'],
  ...['zelmantis', 'chamerune', 'albasteth', 'borealdur', 'arakhron', 'fenrakar'],
]

/**
 * Whether players can see and get a Bakugan: the launch ones always, a season's from the day that season
 * begins. Bakugan not given a season yet stay hidden.
 */
export const isReleased = (id: string, now = Date.now()) => {
  if (OWNER_ONLY.includes(id)) return false
  if (LAUNCH.includes(id)) return true
  const s = seasonOfBakugan(id)
  return !!s && s.season <= currentSeason(now).id
}

/** The Bakugan players can see and get now. */
export const released = () => BAKUGAN.filter((b) => isReleased(b.id))

/** What the showroom and the encyclopedia show: every Bakugan in the owner's own browser, else the released ones. */
export const viewable = () => (devView() ? BAKUGAN : released())
