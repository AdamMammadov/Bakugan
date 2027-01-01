import { viewable } from '../season/release'
import { abilitiesOf, abilityLabel } from './bakugan'
import type { ElementId } from './elements'
import { ATTRIBUTE_GATES, CHARACTER_GATES, COMMAND_GATES, gateElementOf, gateLabel } from './gates'

/** One card of the encyclopedia: an ability card of a Bakugan's form, or a Gate Card. */
export interface DbCard {
  id: string
  name: string
  type: CardType
  attribute: ElementId
  /** The Bakugan it belongs to (an ability card, a Character Gate Card), by name. */
  bakugan: string | null
  /** The form that plays it ("Pyroclast Embral"), for an ability card. */
  user: string | null
  text: string
  /** What it does, in short ("+100G", "NULLIFY", "Pyrus +150"). */
  label: string
  /** G it moves, to sort by. */
  power: number
}

export type CardType = 'ability' | 'attribute-gate' | 'character-gate' | 'command-gate'

export const CARD_TYPES: { id: CardType; label: string }[] = [
  { id: 'ability', label: 'Ability' },
  { id: 'attribute-gate', label: 'Attribute Gate' },
  { id: 'character-gate', label: 'Character Gate' },
  { id: 'command-gate', label: 'Command Gate' },
]

/** Every card there is now: each Bakugan's own cards in each of its forms, and all the Gate Cards. */
export function allCards(): DbCard[] {
  const known = viewable()
  const abilities = known.flatMap((b) =>
    b.evolutions.flatMap((e, form) =>
      abilitiesOf(b, form).map((a): DbCard => ({
        id: `${b.id}-${form}-${a.id}`,
        name: a.name,
        type: 'ability',
        attribute: b.element,
        bakugan: b.name,
        user: e.name,
        text: a.description,
        label: abilityLabel(a),
        power: a.type === 'shield' ? 0 : a.amount,
      })),
    ),
  )
  const gates = [...ATTRIBUTE_GATES, ...CHARACTER_GATES, ...COMMAND_GATES]
    .filter((g) => g.kind !== 'character' || known.some((b) => b.id === g.bakugan))
    .map((g): DbCard => ({
      id: g.id,
      name: g.name,
      type: `${g.kind}-gate`,
      attribute: gateElementOf(g),
      bakugan: g.kind === 'character' ? g.name : null,
      user: null,
      text: g.text,
      label: gateLabel(g),
      power: g.kind === 'character' ? 0 : g.amount,
    }))
  return [...abilities, ...gates]
}
