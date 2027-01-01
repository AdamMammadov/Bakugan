import { BALANCE } from './balance'
import type { ElementId } from './elements'
import { ORIGINAL_ABILITIES, ROSTER } from './roster'

/**
 * How an ability works in battle (a card counts for the battle it is played in; playing one is a move). The higher
 * G-Power wins the clash, and a Bakugan knocked down to 200 G or less is defeated at once:
 * - attack: the Bakugan strikes with it: the opponent's G-Power drops by its amount at once
 * - boost:  raises the user's G-Power
 * - weaken: lowers the opponent's G-Power
 * - drain:  steals G-Power from the opponent (they lose it, the user gains it)
 * - shield: NULLIFY: cancels the opponent's last ability card (its G change is undone)
 * - finisher: wins the battle outright; playable only once its Bakugan has gathered its power with other cards in
 *   the battle (engine FINISHER_CHARGE). Only the owner's own Dharak has one: no card players meet wins by itself
 */
export type AbilityType = 'attack' | 'boost' | 'weaken' | 'drain' | 'shield' | 'finisher'

export type EffectPreset =
  | 'fireball'
  | 'flameWave'
  | 'waterSphere'
  | 'waterJet'
  | 'quake'
  | 'tornado'
  | 'lightBeam'
  | 'shadowOrb'
  | 'shieldDome'
  | 'aura'
  /** A great card's giant beam (Chaos Magnalia's: a Darkus beam and pillar of darkness). */
  | 'chaosBeam'

export interface Ability {
  id: string
  name: string
  description: string
  type: AbilityType
  /** G amount the ability adds, removes or transfers (attack power for attacks). */
  amount: number
  /** Visual effect preset played on activation. */
  effect: EffectPreset
  /** True when the G value is not stated by the wiki and was picked for balance. */
  estimated?: boolean
}

export interface Evolution {
  name: string
  series: string
  gPower: number
  /** Optional models for this form; falls back to the Bakugan's own models. */
  models?: Bakugan['models']
  /** This form's own ability cards; the Bakugan's cards when omitted. */
  abilities?: Ability[]
  /** The Bakugan's own cards at this form's strength (see data/balance.ts), when the form has none of its own. */
  grown?: Ability[]
}

/** A Bakugan in one of its evolved forms (index into `evolutions`). */
export interface Entrant {
  bakugan: Bakugan
  form: number
  /** Ability ids the player has unlocked; all of the Bakugan's cards when omitted. */
  cards?: string[]
  /** G added (or removed) so a matched opponent stands at the player's level. */
  bonusG?: number
  /** Cosmetic colour variant (see season/season.ts SKINS). */
  skin?: string
}

export const formOf = (e: Entrant) => e.bakugan.evolutions[e.form] ?? e.bakugan.evolutions[0]
/** G-Power once the form stands on a Gate Card. */
export const formBrawlG = (e: Entrant) => formOf(e).gPower + (e.bakugan.brawlG - e.bakugan.baseG)
export const formModels = (e: Entrant) => formOf(e).models ?? e.bakugan.models
/** The ability cards a Bakugan has in one of its forms (an evolution can bring cards of its own). */
export const abilitiesOf = (bakugan: Bakugan, form = 0) => 
  bakugan.evolutions[form]?.abilities ?? bakugan.evolutions[form]?.grown ?? bakugan.abilities

export interface Bakugan {
  id: string
  name: string
  element: ElementId
  brawler: string
  series: string
  /** G-Power in ball form and after standing on a Gate Card. */
  baseG: number
  brawlG: number
  description: string
  abilities: Ability[]
  evolutions: Evolution[]
  /**
   * Optional glTF models dropped into /public/models/<id>/.
   * When missing, the viewer renders a procedural placeholder.
   */
  models?: {
    ball?: string
    monster?: string
    /** Extra rotation (radians) if the monster model does not face +Z. */
    monsterYaw?: number
    /** Winged Bakugan hover above the ground instead of standing on it. */
    fly?: boolean
    /**
     * How much the inventory's try-on preview may grow this Bakugan if it is slim (default 1.3, so slim
     * ones keep up with bulky ones); lower for a tall one whose top would leave the preview, below 1 to
     * shrink one whose wings would. (The showroom frames every Bakugan to its stage by itself.)
     */
    fill?: number
    /**
     * How big this Bakugan stands next to the others (1 = normal). A giant (well above 1.4) makes the arena's
     * view pull back so it fits, and the others look small beside it.
     */
    scale?: number
    /**
     * How much bigger than its stage the showroom shows this Bakugan (default 1: it always fits). A giant can
     * reach past the stage's edges, behind the panels.
     */
    stage?: number
    /**
     * How long or wide the model may be, in heights (default 2, flyers 1.25). Long or wide-winged
     * Bakugan are shrunk to fit this, so raise it for those that would otherwise look small.
     */
    length?: number
    /** Recolours the model, e.g. an evolution shown with its base form's model. */
    tint?: { color: string; glow: string }
  }
  /** Has its own Character Gate Card (doubles its power). */
  characterGate?: boolean
}

/**
 * Each Bakugan's ability cards are its own: its character cards from the card database, then the abilities it uses in the anime and the video games, from its
 * page on the Bakugan Wiki (https://bakugan.fandom.com), with their G values halved to the card game's
 * scale. Only a Bakugan with too few of those gets normal ability cards of its attribute. All are picked
 * by tools/data/roster.py (the original six's into ORIGINAL_ABILITIES). `estimated: true` marks cards
 * whose text states no G value; their effect and amount were chosen for balance.
 */
export const BAKUGAN: Bakugan[] = [
  {
    id: 'dragonoid',
    name: 'Dragonoid',
    element: 'pyrus',
    brawler: 'Dan Kuso',
    series: 'Battle Brawlers',
    baseG: 340,
    brawlG: 440,
    // its wings are much bigger than its body, so it is drawn larger and may reach past the showroom's stage
    models: {
      ball: 'models/dragonoid/neo-ball.glb',
      monster: 'models/dragonoid/monster.glb',
      fly: true,
      scale: 1.35,
      stage: 1.5,
    },
    description: 'A proud dragon Bakugan and Dan’s partner, destined to evolve into the Perfect Core guardian.',
    abilities: ORIGINAL_ABILITIES.dragonoid,
    evolutions: [
      { name: 'Dragonoid', series: 'Battle Brawlers', gPower: 340 },
      {
        name: 'Delta Dragonoid',
        series: 'Battle Brawlers',
        gPower: 450,
        models: { monster: 'models/dragonoid/delta.glb', scale: 1.25 },
      },
      // Ultimate has no model of its own yet: Delta's, recoloured
      {
        name: 'Ultimate Dragonoid',
        series: 'Battle Brawlers',
        gPower: 550,
        models: { monster: 'models/dragonoid/delta.glb', scale: 1.3, tint: { color: '#b3121a', glow: '#ffc93c' } },
      },
      {
        name: 'Neo Dragonoid',
        series: 'New Vestroia',
        gPower: 500,
        // made from an anime picture (sent by the player), cut into parts by where they lie (the tail
        // curls round in front of the legs) and skinned, its loose spikes and ribs riding with the spot they sit on;
        // left without an ink outline, which broke up into dark blotches over the ribs
        models: { monster: 'models/dragonoid/neo.glb', scale: 1.15 },
      },
    ],
  },
  {
    id: 'preyas',
    name: 'Preyas',
    element: 'aquos',
    brawler: 'Marucho Marukura',
    series: 'Battle Brawlers',
    baseG: 340,
    brawlG: 440,
    models: { monster: 'models/preyas/monster.glb' },
    description: 'A playful chameleon-like Bakugan that can shift its attribute in the middle of a brawl.',
    abilities: ORIGINAL_ABILITIES.preyas,
    evolutions: [
      { name: 'Preyas', series: 'Battle Brawlers', gPower: 340 },
      { name: 'Preyas II', series: 'Battle Brawlers', gPower: 400 },
      { name: 'Preyas', series: 'New Vestroia', gPower: 500 },
    ],
  },
  {
    id: 'gorem',
    name: 'Gorem',
    element: 'subterra',
    brawler: 'Julie Makimoto',
    series: 'Battle Brawlers',
    baseG: 380,
    brawlG: 480,
    models: { monster: 'models/gorem/monster.glb' },
    description: 'A towering stone warrior with near-impenetrable armour and crushing fists.',
    abilities: ORIGINAL_ABILITIES.gorem,
    evolutions: [
      { name: 'Gorem', series: 'Battle Brawlers', gPower: 380 },
      { name: 'Hammer Gorem', series: 'Battle Brawlers', gPower: 450, models: { monster: 'models/gorem/hammer.glb' } },
      { name: 'Hammer Gorem', series: 'New Vestroia', gPower: 500, models: { monster: 'models/gorem/hammer.glb' } },
    ],
  },
  {
    id: 'skyress',
    name: 'Skyress',
    element: 'ventus',
    brawler: 'Shun Kazami',
    series: 'Battle Brawlers',
    baseG: 360,
    brawlG: 460,
    models: { monster: 'models/skyress/monster.glb', fly: true, length: 1.7 },
    description: 'A phoenix of the winds that can be reborn from its own ashes.',
    abilities: ORIGINAL_ABILITIES.skyress,
    evolutions: [
      { name: 'Skyress', series: 'Battle Brawlers', gPower: 360 },
      {
        name: 'Storm Skyress',
        series: 'Battle Brawlers',
        gPower: 450,
        models: { monster: 'models/skyress/storm.glb', fly: true, length: 1.6 },
      },
    ],
  },
  {
    id: 'tigrerra',
    name: 'Tigrerra',
    element: 'haos',
    brawler: 'Runo Misaki',
    series: 'Battle Brawlers',
    baseG: 340,
    brawlG: 440,
    models: { monster: 'models/tigrerra/monster.glb' },
    description: 'A fierce tiger guardian with razor claws and lightning reflexes.',
    abilities: ORIGINAL_ABILITIES.tigrerra,
    evolutions: [
      { name: 'Tigrerra', series: 'Battle Brawlers', gPower: 340 },
      { name: 'Blade Tigrerra', series: 'Battle Brawlers', gPower: 450, models: { monster: 'models/tigrerra/blade.glb' } },
      { name: 'Blade Tigrerra', series: 'New Vestroia', gPower: 500, models: { monster: 'models/tigrerra/blade.glb' } },
    ],
  },
  {
    id: 'hydranoid',
    name: 'Hydranoid',
    element: 'darkus',
    brawler: 'Masquerade',
    series: 'Battle Brawlers',
    baseG: 450,
    brawlG: 550,
    models: { ball: 'models/hydranoid/ball.glb', monster: 'models/hydranoid/monster.glb', scale: 1.2, length: 2.9 },
    description: 'A ravenous dark dragon that grows more heads — and more power — with each evolution.',
    abilities: ORIGINAL_ABILITIES.hydranoid,
    evolutions: [
      { name: 'Hydranoid', series: 'Battle Brawlers', gPower: 450 },
      {
        name: 'Dual Hydranoid',
        series: 'Battle Brawlers',
        gPower: 480,
        models: { monster: 'models/hydranoid/dual.glb', scale: 1.25 },
      },
      {
        name: 'Alpha Hydranoid',
        series: 'Battle Brawlers',
        gPower: 550,
        // made from an AI redraw of the anime art (sent by the player); its third tail, which came out
        // short and broken off, grown again from a copy of another (tools/ai/regrow_tail.py), its near-black colours
        // matched to the picture, skinned and inked
        models: { monster: 'models/hydranoid/alpha.glb', scale: 0.95 },
      },
    ],
  },
]

// the launch roster: 6 more Bakugan per attribute (src/data/roster.ts)
/** 3D models for roster Bakugan (the roster file itself is generated by tools/data/roster.py). */
const ROSTER_MODELS: Record<string, Bakugan['models']> = {
  ravenoid: { monster: 'models/ravenoid/monster.glb', fly: true },
  harpus: { monster: 'models/harpus/monster.glb', fly: true },
  sirenoid: { monster: 'models/sirenoid/monster.glb', fly: true },
  fourtress: { monster: 'models/fourtress/monster.glb' },
  tentaclear: { monster: 'models/tentaclear/monster.glb', fly: true },
  cycloid: { monster: 'models/cycloid/monster.glb' },
  'preyas-diablo': { monster: 'models/preyas-diablo/monster.glb' },
  trox: { monster: 'models/trox/monster.glb', scale: 1.1 },
  hydorous: { monster: 'models/hydorous/monster.glb', scale: 1.1 },
  howlkor: { monster: 'models/howlkor/monster.glb', scale: 1.15 },
  manion: { monster: 'models/manion/monster.glb', scale: 1.1 },
  pegatrix: { monster: 'models/pegatrix/monster.glb', scale: 1.15 },
  // made from a game render, its face and white armour fixed up from the render, inked and rigged
  nemus: { ball: 'models/nemus/ball.glb', monster: 'models/nemus/monster.glb', scale: 1.1 },
  // made from a picture, tinted towards the art and rigged like the others
  hades: { monster: 'models/hades/monster.glb', scale: 1.15 },
  elfin: { ball: 'models/elfin/ball.glb', monster: 'models/elfin/monster.glb', fly: true, scale: 1.1 },
  // shape made from an anime frame (tail shortened), painted from the same frame, with a
  // drawn face; inked and rigged
  ingram: { ball: 'models/ingram/ball.glb', monster: 'models/ingram/monster.glb', fly: true, scale: 0.8 },
  // made from a picture, its tail mace lifted off the wing it was fused into, inked and rigged
  leonidas: { monster: 'models/leonidas/monster.glb', scale: 1.15 },
  // made from the Wii game's render (lower legs drawn in after the anime), its face painted
  // back from the render, recoloured towards it, inked and rigged
  brontes: { monster: 'models/brontes/monster.glb', scale: 1.05, fill: 1.12 },
  // made from the Wii game's render (recoloured Aquos, a foot and a blade tip drawn in), its
  // face painted back from the render, the armour brightened towards it, inked and rigged
  elico: { monster: 'models/elico/monster.glb', scale: 1, fill: 1 },
  // made from the Wii game's render (a fin tip drawn in), which it turned into a front-facing
  // flyer with both wings spread; inked and rigged
  altair: { monster: 'models/altair/monster.glb', fly: true, scale: 0.85 },
  wilda: { monster: 'models/wilda/monster.glb', scale: 1.15 },
  // made from an anime picture (a tail blade it left floating removed); the orange spots on the
  // armour it lost painted back after the picture, the nose horn and eyes repainted, inked and rigged
  helios: { monster: 'models/helios/monster.glb', fly: true, length: 1.6, fill: 0.66 },
  // ripped from Bakugan Battle Brawlers (Xbox 360); its T-posed arms bent down, skinned and inked
  vladitor: { ball: 'models/vladitor/ball.glb', monster: 'models/vladitor/monster.glb', scale: 1.1 },
  // made from a picture (sent by the player), recoloured to the art's browns and near-black armour,
  // its eye visor repainted; skinned and inked (inkThin keeps the outline from specking through its bumpy surface)
  'premo-vulcan': { monster: 'models/premo-vulcan/monster.glb', scale: 1.1 },
  // ripped from Bakugan Battle Brawlers (Xbox 360) in the game's own Pyrus colours; skinned and inked
  falconeer: { monster: 'models/falconeer/monster.glb', fly: true, length: 1.6 },
  // ripped from Bakugan Battle Brawlers (Xbox 360) in the game's own Aquos colours; skinned and inked
  robotallion: { monster: 'models/robotallion/monster.glb' },
  // ripped from Bakugan Battle Brawlers (Xbox 360) with the game's Pyrus textures (the rip's material points at
  // its Subterra ones); skinned and inked, with its ball from the same game
  saurus: { ball: 'models/saurus/ball.glb', monster: 'models/saurus/monster.glb' },
  // ripped from Bakugan Battle Brawlers (Xbox 360) in the game's Ventus colours; skinned and inked (inkThin keeps the
  // outline from specking through its paper-thin wings), with its ball from the same game
  monarus: { ball: 'models/monarus/ball.glb', monster: 'models/monarus/monster.glb', fly: true, scale: 0.75 },
  // ripped from Bakugan Battle Brawlers (Xbox 360) in the game's Darkus colours; skinned and inked, with its ball
  'fear-ripper': { ball: 'models/fear-ripper/ball.glb', monster: 'models/fear-ripper/monster.glb' },
  // ripped from Bakugan Battle Brawlers (Xbox 360) with the game's Haos textures (the rip's material points at its
  // Darkus ones); its T-posed arms bent down, skinned and inked, with its ball
  laserman: { ball: 'models/laserman/ball.glb', monster: 'models/laserman/monster.glb' },
  // made from an AI picture after two anime frames (sent by the player); a hole in its back capped,
  // the brown lifted and the leg armour turned bronze after the picture; skinned and inked
  baliton: { monster: 'models/baliton/monster.glb', scale: 0.85 },
  // the game owner's own Bakugan: made from an AI picture after the anime (sent by the owner); the
  // glowing wing markings brightened to the picture's green; skinned and inked (inkThin for the thin wings)
  dharak: { monster: 'models/dharak/monster.glb', fly: true, scale: 2.3, length: 1.7, stage: 1.6 },
  // the game's own design, drawn in code (tools/monsters/embral.py): an ember dragon crouched to spring, red pebbled
  // hide, brass plates down its front, black lava with fire in its cracks over brow, chest, shoulders and shins, flames
  // standing between its horns and at the end of its tail. A winged giant standing on its legs. Its ball is
  // drawn in code too (tools/balls/embral.py): closed, a ball of red scales in black armour, its head folded down in front,
  // the wings laid round the back; as it opens, each piece comes out on its own path: head, arms, legs, wings and a
  // tail with fire at its end
  embral: { ball: 'models/embral/ball.glb', monster: 'models/embral/monster.glb', scale: 2, length: 1.7, stage: 1.3 },
  // the game's own design, drawn in code (tools/monsters/tidevane.py): a sea dragon knight, its night-blue hide spotted
  // like a whale shark's, a manta's fins behind it for a cloak, breastplate, shoulders and knees of ribbed shell let into
  // gold; the tide lines, eyes and trident tips glow. A winged giant standing on its legs, its trident in its right hand.
  // Its ball is drawn in code (tools/balls/tidevane.py): closed, a ball of deep blue scales with a spiral shell on each
  // side; as it opens, the shells ride out on its shoulders, its wide fins spread and it draws its trident from inside
  tidevane: { ball: 'models/tidevane/ball.glb', monster: 'models/tidevane/monster.glb', scale: 2, length: 1.7, stage: 1.3 },
  // the game's own Terra Bakugan, drawn in code (tools/monsters/cragmaul.py): a low, heavy beast on four legs under
  // banded plates of cracked sandstone, a ridge of six-sided amber crystals on its back and more at its knees and on its
  // tail's maul, a horned head with a stone shield behind it. Long and low, so it is given its whole length. Its ball is
  // drawn in code
  // (tools/balls/cragmaul.py): closed, a shell of sand-coloured rock with the bone-crested head sunk in its ring; as it
  // opens, the shell parts in two halves, the crystals stand up from under it, the head, legs and maul tail come out
  cragmaul: { ball: 'models/cragmaul/ball.glb', monster: 'models/cragmaul/monster.glb', scale: 1.3, length: 2.2, stage: 0.92 },
  // the game's own Ventus Bakugan, drawn in code (tools/monsters/aeryx.py): a great green eagle with a white breast, a
  // crest of pale plumes, wide wings and a fan of tail feathers, every quill and covert its own; its eyes and the leaf of
  // light in its breast glow. It hovers, its wings spread, so it is
  // given their whole span. Its ball is drawn in code (tools/balls/aeryx.py): closed, an eagle
  // asleep with its wings drawn round it, its hooked beak on its breast; as it opens, the wings go up feather by
  // feather, the head rises on its neck, the tail fans out and it stands on its talons
  aeryx: { ball: 'models/aeryx/ball.glb', monster: 'models/aeryx/monster.glb', fly: true, scale: 1.3, length: 2.2 },
  // the game's own Haos Bakugan, drawn in code (tools/monsters/scarion.py): a great beetle of light on six jointed legs,
  // pearl enamel let into gold, a twin pair of long horns arching forward from its shield, hung with gold beads, a gold
  // horn on its nose and faceted cyan eyes that glow; its middle pair of legs stays with the body. Its ball is
  // drawn in code (tools/balls/scarion.py): closed, a scarab rolled up under its wing cases; as it opens, the cases
  // swing off its back, veined wings unfold from under them, its twin horns rise and it stands on six jointed legs
  scarion: { ball: 'models/scarion/ball.glb', monster: 'models/scarion/monster.glb', scale: 1.35, length: 2.3, stage: 0.95 },
  // the game's own Darkus Bakugan, drawn in code (tools/monsters/noxaris.py) after the owner's own design: a centaur
  // knight of the eclipse in violet plate edged with beaten silver, mail under it, a horned helmet before a ring of blunt
  // spikes, a crescent-bladed staff and a round shield with a moon on it. One skin on a skeleton (helmet, both arms with
  // the forelegs, hind legs, tail), inked. Its staff and halo reach high over it, so it is shown two sizes up to stand
  // level with the others. Its ball is drawn in code
  // (tools/balls/noxaris.py): closed, a knight rolled up in his cloak, his shield on one side, his moon-bladed staff
  // in his fist on the other; as it opens, four horse's legs lift it, the knight rises out of it, the shield comes off
  // the ball's side onto his arm, the cloak streams behind him and a crescent stands at his back
  noxaris: { ball: 'models/noxaris/ball.glb', monster: 'models/noxaris/monster.glb', scale: 1.95 },
  // the game's own second Pyrus Bakugan, drawn in code (tools/monsters/kilnar.py): a crimson ape that is its own forge,
  // a barred furnace in its beaten copper breastplate, two flues burning on its back (live fire), iron gauntlets it
  // leans its weight on. One skin on a skeleton (neck, head, jaw, both arms), inked. Its ball is drawn in code too
  // (tools/balls/kilnar.py): closed, the ape curled round its own furnace, its face over the barred fire door, both iron
  // fists under it and the flues folded down its back plate; as it opens, it comes up on its gauntlets, the head rises,
  // the flues stand up and the leather apron drops
  kilnar: { ball: 'models/kilnar/ball.glb', monster: 'models/kilnar/monster.glb', scale: 1.7 },
  // the game's own second Aquos Bakugan, drawn in code (tools/monsters/thalgrim.py): a giant octopus, dark as deep water,
  // its blue rings alight, in a drowned helmet of green bronze with red coral on it, a bronze collar and a rope belt hung
  // with glass floats; one arm wound round an anchor, one holding a ship's wheel. One skin on a skeleton (head, beard,
  // both raised arms, hind arms), inked. Its ball is drawn in code too (tools/balls/thalgrim.py): closed, the octopus
  // wound up in its own arms under the helmet, the anchor hugged below its beard, the wheel over its back; as it opens, it
  // stands up on six arms and swings out the anchor and the wheel
  thalgrim: { ball: 'models/thalgrim/ball.glb', monster: 'models/thalgrim/monster.glb', scale: 1.9 },
  // the game's own second Subterra Bakugan, drawn in code (tools/monsters/gurzhan.py): a war mammoth in long umber hair, one
  // whole tusk and one broken and capped with gold, a knotted carpet on its back, copper kettledrums on its shoulders, a gold
  // plate with a turquoise on its brow. One skin on a skeleton (head, trunk, legs, tail), inked. Its ball is drawn in code
  // too (tools/balls/gurzhan.py): closed, the mammoth rolled up in its carpet, trunk down in front and the tusks laid round
  // the sides under the drums; as it opens, it stands up on its feet and swings its head and tusks out
  gurzhan: { ball: 'models/gurzhan/ball.glb', monster: 'models/gurzhan/monster.glb', scale: 1.5 },
  // the game's own second Ventus Bakugan, drawn in code (tools/monsters/yelvorn.py): a tall silver stag whose antlers are two
  // junipers bent back by the wind, hung with bronze bells, a cloak of leaves over its back, a ring of jade on a red cord
  // and silk streamers along its flanks. One skin on a skeleton (neck, head, legs, tail, streamers), inked. Its ball is drawn
  // in code too (tools/balls/yelvorn.py): closed, the stag curled up with its head along its own flank and the streamers
  // wound round it; as it opens, it stands up, the neck rises and the streamers fly out behind
  yelvorn: { ball: 'models/yelvorn/ball.glb', monster: 'models/yelvorn/monster.glb', scale: 1.9 },
  // the game's own second Haos Bakugan, drawn in code (tools/monsters/kaolith.py): a guardian lion-dog of white porcelain,
  // broken once and mended with gold, mane and tail of honey-coloured glaze, clouds brushed on it in cobalt, one paw on a lamp
  // of gold openwork. One skin on a skeleton (neck, head, jaw, legs, tail), inked. Its ball is drawn in code too
  // (tools/balls/kaolith.py): closed, the guardian curled up round its lamp; as it opens, it gets up and puts a paw on it
  kaolith: { ball: 'models/kaolith/ball.glb', monster: 'models/kaolith/monster.glb', scale: 1.6 },
  // the game's own second Darkus Bakugan, drawn in code (tools/monsters/vesperoth.py): a great bat on its knuckles, amethyst
  // grown into its back, wings half furled round it, leather outside and a sky of stars inside. One skin on a skeleton (neck,
  // head, jaw, arms, legs, wings), inked. Its ball is drawn in code too (tools/balls/vesperoth.py): closed, the bat asleep in
  // its own wings; as it opens, the wings come apart and show the sky on their inside
  vesperoth: { ball: 'models/vesperoth/ball.glb', monster: 'models/vesperoth/monster.glb', scale: 1.7 },
  // ---- Season 1: twelve of the game's own, drawn in code (tools/monsters/<id>.py, tools/balls/<id>.py), one skin on a skeleton,
  // inked; each ball closed and open drawn in code too
  // Pyrus: a fox with paper lanterns lit on its tails. Its ball: closed, the fox asleep under its own tails and
  // lanterns; as it opens, the tails go up and every lantern with them.
  fanarix: { ball: 'models/fanarix/ball.glb', monster: 'models/fanarix/monster.glb', scale: 1.5 },
  // Pyrus: a scorpion of blown glass, the colours still moving in it, its sting a drop that has not fallen. Its
  // ball: closed, a glassmaker's ball of a thousand little flowers, tail and tongs folded on it; as it opens,
  // tail and tongs come up.
  vitrok: { ball: 'models/vitrok/ball.glb', monster: 'models/vitrok/monster.glb', scale: 1.32 },
  // Aquos: the old toad of the lotus pond, leaves over its back and a flower open on top. Its ball: closed, a
  // pond's leaves folded shut over the sleeping toad; as it opens, it puffs up its throat and the flower opens.
  nilugor: { ball: 'models/nilugor/ball.glb', monster: 'models/nilugor/monster.glb', scale: 1.45 },
  // Aquos: a jellyfish that moved in under a sunken ballroom's chandelier and put on the mask it found there.
  // Its ball: closed, a bell of blue enamel hung with pearls; as it opens, the gown comes out and the candles
  // stand up.
  velmeris: { ball: 'models/velmeris/ball.glb', monster: 'models/velmeris/monster.glb', scale: 1.8 },
  // Terra: a pangolin of roof tiles with a whole hill town on its back and the key of the gate in its claws.
  // Its ball: closed, the pangolin rolled up round the town, key in hand; as it opens, the town is on its back
  // again.
  pangrell: { ball: 'models/pangrell/ball.glb', monster: 'models/pangrell/monster.glb', scale: 1.35 },
  // Terra: a serpent that wears the tiles of the palace it slept under, its hood the painted ceiling. Its ball:
  // closed, the serpent coiled with its hood spread over the coils; as it opens, it stands up out of them.
  sahrakesh: { ball: 'models/sahrakesh/ball.glb', monster: 'models/sahrakesh/monster.glb', scale: 1.7 },
  // Ventus: a wandering mantis with a straw hat, a saffron scarf and two blunt blades of old jade. Its ball:
  // closed, a ball of woven cane under the straw hat; as it opens, the wanderer stands up and draws.
  zelmantis: { ball: 'models/zelmantis/ball.glb', monster: 'models/zelmantis/monster.glb', scale: 1.75 },
  // Ventus: a chameleon with the stair of a drowned temple grown along its back, a wind sign lit in every
  // stone. Its ball: closed, the chameleon rolled up in its tail with the stones round it; as it opens, the
  // stones stand up along its back.
  chamerune: { ball: 'models/chamerune/ball.glb', monster: 'models/chamerune/monster.glb', scale: 1.5 },
  // Haos: the temple cat, cut from honey-veined alabaster, wings of enamelled feathers and the disc of the
  // morning between them. Its ball: closed, the cat behind its folded enamel wings; as it opens, the wings part
  // and the disc rises.
  albasteth: { ball: 'models/albasteth/ball.glb', monster: 'models/albasteth/monster.glb', scale: 1.6 },
  // Haos: the white bear that keeps the lighthouse: a knitted cowl, the great lens on one arm, an anchor in the
  // other paw. Its ball: closed, the bear rolled up in its knitting with its paws over the edge, the lens let
  // into its back; as it opens, it takes lens and anchor up.
  borealdur: { ball: 'models/borealdur/ball.glb', monster: 'models/borealdur/monster.glb', scale: 1.8 },
  // Darkus: a spider of blued steel and brass that lives in a great stopped watch, a row of loupes for eyes.
  // Its ball: closed, a clock made round, its hands at a quarter to midnight and its legs folded round it; as
  // it opens, the legs step out.
  arakhron: { ball: 'models/arakhron/ball.glb', monster: 'models/arakhron/monster.glb', scale: 1.6 },
  // Darkus: the wolf that was chained under the open sky until its coat took the night in; it wears the collar
  // and the broken chains. Its ball: closed, the wolf asleep in its tail, three chains round it and one lock on
  // all three; as it opens, the chains have given.
  fenrakar: { ball: 'models/fenrakar/ball.glb', monster: 'models/fenrakar/monster.glb', scale: 1.6 },
  // made from an anime picture (sent by the player); its wings are crystal sheets, so the outline
  // skips thin spots (inkThin); skinned and inked
  rubanoid: { monster: 'models/rubanoid/monster.glb', length: 1.6 },
}
for (const b of ROSTER) if (ROSTER_MODELS[b.id]) b.models = ROSTER_MODELS[b.id]
const magma = ROSTER.find((b) => b.id === 'wilda')?.evolutions.find((e) => e.name === 'Magma Wilda')
const angelo = ROSTER.find((b) => b.id === 'preyas-diablo')?.evolutions.find((e) => e.name === 'Preyas Angelo')
if (angelo) angelo.models = { monster: 'models/preyas-diablo/angelo.glb' }
if (magma)
  // made from a picture, recoloured to the art and rigged like the others
  magma.models = { monster: 'models/wilda/magma.glb', ball: 'models/wilda/magma-ball.glb', scale: 1.2 }
const saint = ROSTER.find((b) => b.id === 'nemus')?.evolutions.find((e) => e.name === 'Saint Nemus')
if (saint) saint.models = { ...ROSTER_MODELS.nemus, ball: 'models/nemus/saint-ball.glb', scale: 1.2 }
const alto = ROSTER.find((b) => b.id === 'brontes')?.evolutions.find((e) => e.name === 'Alto Brontes')
// made from an anime still (lower legs drawn in), its face painted back from it
if (alto) alto.models = { monster: 'models/brontes/alto.glb', scale: 0.95, fill: 1.12 }
const master = ROSTER.find((b) => b.id === 'ingram')?.evolutions.find((e) => e.name === 'Master Ingram')
// made from the Wii game's render, its visor and red eyes painted back on, inked and rigged; it
// keeps Ingram's ball and stands rather than flies
if (master) master.models = { ...ROSTER_MODELS.ingram, monster: 'models/ingram/master.glb', fly: false, fill: 1.12, scale: 0.95 }
const knight = ROSTER.find((b) => b.id === 'percival')?.evolutions.find((e) => e.name === 'Knight Percival')
if (knight) knight.models = { ball: 'models/percival/knight-ball.glb' }
const omega = ROSTER.find((b) => b.id === 'leonidas')?.evolutions.find((e) => e.name === 'Omega Leonidas')
// ripped from Bakugan Battle Brawlers (Xbox 360) with the game's Darkus textures (the rip's material points at its Haos
// ones), skinned and inked, with its ball from the same game
if (omega)
  omega.models = { monster: 'models/leonidas/omega.glb', ball: 'models/leonidas/omega-ball.glb', scale: 1.15, length: 2.1 }
const battleAx = ROSTER.find((b) => b.id === 'vladitor')?.evolutions.find((e) => e.name === 'Battle Ax Vladitor')
// ripped from Bakugan Battle Brawlers (Xbox 360), its T-posed arms bent down and its axe (left standing behind its
// back in the rip) put in its right hand as in the game's art; skinned and inked, with its ball from the same game.
// The axe reaches above its head, so it is drawn a little larger to keep the body as big as Vladitor's
if (battleAx)
  battleAx.models = { monster: 'models/vladitor/battle-ax.glb', ball: 'models/vladitor/battle-ax-ball.glb', scale: 1.25 }
const minx = ROSTER.find((b) => b.id === 'elfin')?.evolutions.find((e) => e.name === 'Minx Elfin')
// made from an anime picture (sent by the player), the bits floating loose round it dropped, skinned
// (small pieces riding with the spot they sit on) and left without an ink outline, which broke up over it; it keeps
// Elfin's ball. Caught mid-leap, so it stands on its toes rather than hovering (floating put its head off the screen)
if (minx) minx.models = { ...ROSTER_MODELS.elfin, monster: 'models/elfin/minx.glb', fly: false, scale: 1 }
const phantom = ROSTER.find((b) => b.id === 'dharak')?.evolutions.find((e) => e.name === 'Phantom Dharak')
// made from an AI picture after the anime (sent by the owner), its wing markings brightened, cut into
// parts by where they lie (the arms reach in front of the wings) and skinned; its ball is an unused model from
// Bakugan: Defenders of the Core (DS). A giant like Dharak, standing on its legs
if (phantom)
  phantom.models = {
    monster: 'models/dharak/phantom.glb',
    ball: 'models/dharak/phantom-ball.glb',
    scale: 2.3,
    length: 1.7,
    stage: 1.25,
  }

const pyroclast = ROSTER.find((b) => b.id === 'embral')?.evolutions.find((e) => e.name === 'Pyroclast Embral')
// Embral evolved, from the owner's own model: its unpainted flames taken off (the game draws live fire on its crown and
// tail instead), its armour turned to obsidian split by glowing lava cracks, embers in its scales, the magma heart in
// its chest and both eyes aglow (two alike, where its eyeballs are). The model came as a thin double wall with holes,
// open armour plates and claws in two halves: it wears one closed skin now (holes sealed, its hollow filled, loose
// halves joined, its cut-off tail end given a tapered tip), so nothing of its inside shows and no piece comes apart
// as it moves; skinned and inked. Its ball is drawn in code (tools/balls/pyroclast.py): closed, a volcano of broken
// obsidian with fire between its plates, a crater on each side, the masked head under its horns and a molten heart;
// open, four wings, craters burning on its shoulders and a molten mace on its tail
if (pyroclast)
  pyroclast.models = {
    ...ROSTER_MODELS.embral,
    ball: 'models/embral/pyroclast-ball.glb',
    monster: 'models/embral/pyroclast.glb',
    // (as big as before: the specks that once floated over its head no longer count in its height)
    scale: 1.92,
    stage: 1.25,
  }

const leviathan = ROSTER.find((b) => b.id === 'tidevane')?.evolutions.find((e) => e.name === 'Leviathan Tidevane')
// Tidevane evolved, built for the game shape by shape and unlike the dragons that stand on two legs: a sea serpent's
// coils on the ground instead of legs, its tail rising beside it to a crescent fin; a knight's armoured chest and arms;
// an eel-dragon's head on a long neck, with a jaw that opens and a webbed hood that flares behind it; a sail down its
// back; and a great golden trident whose three prongs burn with live water-fire, held aslant in its right fist (the
// fingers closed round the shaft). Its pale belly band follows the body's curve down and along the ground. One
// seamless body, skinned and inked.
// Its ball is drawn in code (tools/balls/leviathan.py): closed, the serpent wound round itself coil on coil, its webbed
// frill laid over the crown; as it opens, its neck rises out of the coils, the frill flares, horned shoulder plates and
// arms come out with the trident and its tail lies round it on the ground
if (leviathan)
  leviathan.models = {
    ...ROSTER_MODELS.tidevane,
    ball: 'models/tidevane/leviathan-ball.glb',
    monster: 'models/tidevane/leviathan.glb',
    scale: 2.15,
    length: 1.7,
    stage: 1.3,
  }

const monolith = ROSTER.find((b) => b.id === 'cragmaul')?.evolutions.find((e) => e.name === 'Monolith Cragmaul')
// Cragmaul evolved, from the owner's own model, coloured after the owner's picture: clear amber crystals crowding its
// spine, knees, nose and tail club that glow from within (the model's own facets and streaks kept, the facets that
// came out half dark filled in), dark granite plates with molten lava glowing in the cracks between them, tan brow
// and cheek horns, tusks and claws, and glowing amber eyes under its helm. Given one closed skin, cut into its neck,
// head, jaw (the tusks stay with the upper lip), four legs, tail and club, skinned and inked.
// Its ball is drawn in code (tools/balls/monolith.py): closed, black basalt lit by amber seams under a crown of crystals,
// the ram's horns curled at its sides; as it opens, the side shields slide out on shafts of crystal, the crown grows and
// it stands up on legs of stacked stone
if (monolith)
  monolith.models = {
    ...ROSTER_MODELS.cragmaul,
    ball: 'models/cragmaul/monolith-ball.glb',
    monster: 'models/cragmaul/monolith.glb',
    scale: 1.8,
    length: 2.5,
    stage: 1,
  }

const tempest = ROSTER.find((b) => b.id === 'aeryx')?.evolutions.find((e) => e.name === 'Tempest Aeryx')
// Aeryx evolved, from the owner's own model: a great green bird standing on armoured legs, its wings raised, a jade
// crest, a breastplate with a glowing gem and three long tail plumes. Given one closed skin (the middle plume, which
// stood loose behind the body, joined to its back), its eyes and gem made to glow, cut into its head, wings, tail and
// legs, skinned and inked. It stands rather than hovers.
// Its ball is drawn in code (tools/balls/tempest.py): closed, a whirl of curved feathers round an eye of light on each
// side, the masked head over a white breastplate; as it opens, it stands up on a wader's long legs, its neck rises in
// an S, the wings arch under silver blades and the tail plumes are thrown up behind it
if (tempest)
  tempest.models = {
    ...ROSTER_MODELS.aeryx,
    ball: 'models/aeryx/tempest-ball.glb',
    monster: 'models/aeryx/tempest.glb',
    fly: false,
    scale: 1.7,
    length: 2.2,
  }

const nightfall = ROSTER.find((b) => b.id === 'noxaris')?.evolutions.find((e) => e.name === 'Nightfall Noxaris')
// Noxaris evolved, from the owner's own model: the centaur knight with great violet wings banded in black and silver,
// a cyan gem at each wing's root, magenta stones on its chest, a gear ring turning inside its spiked halo and a jagged
// silver crescent on its staff. Given one closed skin (its many loose plates, a few millimetres apart in the owner's
// tool, joined into one), its chest stones and wing gems made to glow (its halo softly), cut into its helmet, wings and
// legs (the foreleg its staff stands against stays planted), skinned and inked.
// Its ball is drawn in code (tools/balls/nightfall.py): closed, the knight folded into a sphere of violet and black
// plates, its helmet and chest stones in front, the shield and the gear with the staff's crescent on its sides, its
// wings laid round the back under the halo; as it opens, the same ball lets its pieces out, each on its own
// path: the legs push it up, the helmet rises, the halo stands up behind it, the wings unfold, the discs slide out on
// their pistons and the arms bring out the staff
if (nightfall)
  nightfall.models = {
    ...ROSTER_MODELS.noxaris,
    ball: 'models/noxaris/evo-ball.glb',
    monster: 'models/noxaris/evo.glb',
    scale: 1.7,
  }

const crucible = ROSTER.find((b) => b.id === 'kilnar')?.evolutions.find((e) => e.name === 'Crucible Kilnar')
// Kilnar evolved, drawn in code (tools/monsters/crucible.py): the forge ape risen onto two legs as a silver-maned king in
// black iron and gold, a crucible of molten metal in its breast, a brazier on each shoulder and four flues fanned on its
// back (live fire on them), a hammer with an anvil for a head in its right hand. One skin on a skeleton, inked. Its ball
// is drawn in code too (tools/balls/crucible.py): closed, its crown shut over a dome of molten metal, a brazier in each
// flank and the hammer slung on its back; as it opens it stands up out of it, flues fanned and hammer in hand
if (crucible)
  crucible.models = {
    ...ROSTER_MODELS.kilnar,
    ball: 'models/kilnar/evo-ball.glb',
    monster: 'models/kilnar/evo.glb',
    scale: 1.8,
  }

const maelstrom = ROSTER.find((b) => b.id === 'thalgrim')?.evolutions.find((e) => e.name === 'Maelstrom Thalgrim')
// Thalgrim evolved, drawn in code (tools/monsters/maelstrom.py): grown too great for a helmet, it wears a whole wrecked
// galleon the way a hermit crab wears a shell: its face in the torn bow under a crown of white coral, a bronze cannon in
// each of two arms, lit stern windows and lanterns, a torn sail with its ring painted on it. One skin on a skeleton,
// inked. Its ball is drawn in code too (tools/balls/maelstrom.py): closed, the wreck rolled into a ball and held shut by
// six arms; as it opens it stands up on them, the head rises out of the broken hull, castle and mast behind it, guns out
if (maelstrom)
  maelstrom.models = {
    ...ROSTER_MODELS.thalgrim,
    ball: 'models/thalgrim/evo-ball.glb',
    monster: 'models/thalgrim/evo.glb',
    scale: 2.1,
  }

const warlord = ROSTER.find((b) => b.id === 'gurzhan')?.evolutions.find((e) => e.name === 'Warlord Gurzhan')
// Gurzhan evolved, drawn in code (tools/monsters/warlord.py): got up on two legs, a chieftain in a coat of copper plates
// laced with indigo, a fluted helmet with a horsehair crest, an indigo carpet for a cloak and the broken tusk cast anew in
// gold; a flanged mace (a gurz) in one hand, a round enamelled shield on the other arm. One skin on a skeleton, inked. Its
// ball is drawn in code too (tools/balls/warlord.py)
if (warlord)
  warlord.models = {
    ...ROSTER_MODELS.gurzhan,
    ball: 'models/gurzhan/evo-ball.glb',
    monster: 'models/gurzhan/evo.glb',
    scale: 2.05,
  }

const monsoon = ROSTER.find((b) => b.id === 'yelvorn')?.evolutions.find((e) => e.name === 'Monsoon Yelvorn')
// Yelvorn evolved, drawn in code (tools/monsters/monsoon.py): a long serpent of the upper air in a coat of leaf-like scales
// with a white mane, bronze-shod forelegs, its antlers grown into two trees in flower and a temple bell on its neck cord.
// One skin on a skeleton (neck, head, jaw, forelegs, tail, streamers), inked. Its ball is drawn in code too
// (tools/balls/monsoon.py)
if (monsoon)
  monsoon.models = {
    ...ROSTER_MODELS.yelvorn,
    ball: 'models/yelvorn/evo-ball.glb',
    monster: 'models/yelvorn/evo.glb',
    scale: 2.2,
  }

const seraph = ROSTER.find((b) => b.id === 'kaolith')?.evolutions.find((e) => e.name === 'Seraph Kaolith')
// Kaolith evolved, drawn in code (tools/monsters/seraph.py): the windows of its lost temple grown into wings of coloured glass
// in gold leading, the mane straightened into rays, a crown, the rose window on its breast and the lamp on the end of its
// tail. One skin on a skeleton (neck, head, jaw, legs, tail, wings), inked. Its ball is drawn in code too (tools/balls/seraph.py)
if (seraph)
  seraph.models = {
    ...ROSTER_MODELS.kaolith,
    ball: 'models/kaolith/evo-ball.glb',
    monster: 'models/kaolith/evo.glb',
    scale: 2.1,
  }

const requiem = ROSTER.find((b) => b.id === 'vesperoth')?.evolutions.find((e) => e.name === 'Requiem Vesperoth')
// Vesperoth evolved, drawn in code (tools/monsters/requiem.py): the bat on its hind legs, wings open with the sky and the moon
// on them, an organ of eleven silver pipes on its back, crystals on its shoulders and a silver moon on its brow. One skin on
// a skeleton (neck, head, jaw, arms, legs, wings), inked. Its ball is drawn in code too (tools/balls/requiem.py)
if (requiem)
  requiem.models = {
    ...ROSTER_MODELS.vesperoth,
    ball: 'models/vesperoth/evo-ball.glb',
    monster: 'models/vesperoth/evo.glb',
    scale: 2.2,
  }

const zenith = ROSTER.find((b) => b.id === 'scarion')?.evolutions.find((e) => e.name === 'Zenith Scarion')
// Scarion evolved, from the owner's own model: a great beetle of light in bronze and gold armour on six clawed legs, a
// pearl helm under a crest of cyan crystals, one great curved horn hung with gold beads arching over its head, a gold
// horn on its face and cyan light glowing between its plates. Given one closed skin, its crystals, eyes and the light
// between its plates made to glow, cut into its face horn and its front and back legs (the middle pair stay with the
// body), skinned and inked.
// Its ball is drawn in code (tools/balls/zenith.py): closed, a stag beetle rolled up in six striped plates, its toothed
// jaws shut round a pearl mask; as it opens, the plates turn out like petals round a bed of light crystals, four
// high-kneed legs lift it and its two digging arms reach out before it
if (zenith)
  zenith.models = {
    ...ROSTER_MODELS.scarion,
    ball: 'models/scarion/zenith-ball.glb',
    monster: 'models/scarion/zenith.glb',
    scale: 1.7,
    length: 2.3,
  }

// The evolutions of the twelve of Season 1, drawn in code (tools/monsters/<name>.py), one skin on a skeleton, inked; each ball closed and
// open drawn in code too (tools/balls/<name>.py). The number is the size in the arena.
const SEASON_1_EVOLVED: Record<string, number> = {
  // the fox grown to its nine tails in a fireman's coat of indigo cloth, a great standing lantern in hand. Its ball: nine tails closed
  // over the coat, a lantern between each two
  'Vigil Fanarix': 1.95,
  // the scorpion with a furnace for a body and two stings, its mane pulled out of hot glass, the blowpipe in its claws. Its ball: the
  // furnace shut, flames in its panes
  'Molten Vitrok': 1.6,
  // the toad with the great drum on its belt and a hoop of thunder drums behind it. Its ball: the drums drawn in round it, the gong in front
  'Stormdrum Nilugor': 1.95,
  // the jellyfish in a cage crinoline of silver, a laughing and a weeping mask in its hands. Its ball: the cage shut, the three faces in it
  'Masquerade Velmeris': 2.2,
  // the pangolin with a walled city on its back, the gate for a shield. Its ball: the town inside its walls, all eight towers up
  'Citadel Pangrell': 1.95,
  // the serpent riding its flying carpet, seven leaves of tile open behind the hood. Its ball: the carpet drawn up round it
  'Mirage Sahrakesh': 2,
  // the mantis with four blades and both paper fans open to the full round, the sea painted on them. Its ball: the fans shut round it
  'Typhoon Zelmantis': 2.15,
  // the chameleon with three temple gates on its back and the sunstone in its tail. Its ball: the calendar stone of the temple
  'Solstice Chamerune': 1.85,
  // the cat with the sun for a mane, four wings and a globe of lapis under its paw. Its ball: the globe, the noon line standing round it
  'Meridian Albasteth': 2,
  // the bear with the lantern room of the lighthouse on its head, in a cloak of sails. Its ball: the lantern room itself
  'Beacon Borealdur': 2.2,
  // the spider with the tall clock on its back and the clock's two hands to fight with. Its ball: the clock turned to a ball of walnut
  'Midnight Arakhron': 2,
  // the wolf loose at last, the black sun in the curve of its tail. Its ball: the black sun, the corona streaming back from it
  'Eclipse Fenrakar': 2,
}
for (const b of ROSTER)
  for (const e of b.evolutions) {
    const scale = SEASON_1_EVOLVED[e.name]
    if (scale) e.models = { ...ROSTER_MODELS[b.id], ball: `models/${b.id}/evo-ball.glb`, monster: `models/${b.id}/evo.glb`, scale }
  }

BAKUGAN.push(...ROSTER)

/**
 * A deck with its fair amounts and order (data/balance.ts): no Bakugan is stronger than another at the same G-Power.
 * A card's text states its new G.
 */
function balanced(key: string, cards: Ability[]): Ability[] {
  const fair = BALANCE[key]
  if (!fair) return cards
  const order = Object.keys(fair)
  return cards
    .map((a) => {
      const amount = fair[a.id] ?? a.amount
      const said = new RegExp(`(?<![\\d,])${a.amount}(?= G)`)
      return amount === a.amount ? a : { ...a, amount, description: a.description.replace(said, String(amount)) }
    })
    .sort((a, b) => order.indexOf(a.id) - order.indexOf(b.id))
}

for (const b of BAKUGAN) {
  const own = b.abilities
  b.abilities = balanced(b.id, own)
  b.evolutions.forEach((e, form) => {
    if (e.abilities) e.abilities = balanced(`${b.id}/${form}`, e.abilities)
    else if (BALANCE[`${b.id}/${form}`]) e.grown = balanced(`${b.id}/${form}`, own)
  })
}

export const bakuganForElement = (element: ElementId) => BAKUGAN.filter((b) => b.element === element)

/** Short label for an ability's battle effect, e.g. "+100G" or "NULLIFY". */
export function abilityLabel(a: Ability) {
  switch (a.type) {
    case 'attack':
      return `${a.amount} ATK`
    case 'boost':
      return `+${a.amount}G`
    case 'weaken':
      return `−${a.amount}G FOE`
    case 'drain':
      return `STEAL ${a.amount}G`
    case 'shield':
      return 'NULLIFY'
    case 'finisher':
      return 'WIN'
  }
}

/** G-Power an ability adds to its user outside of battle (the Viewer's showcase). */
export const abilitySelfBonus = (a: Ability) =>
  a.type === 'shield' || a.type === 'weaken' || a.type === 'finisher' ? 0 : a.amount

/** Plain-language summary of what an ability does in the arena. */
export function battleEffect(a: Ability) {
  switch (a.type) {
    case 'attack':
      return `Strikes the opponent at once: its G-Power drops by ${a.amount} for this battle. Knocked down to 200 G or less, it is defeated.`
    case 'boost':
      return `Raises your G-Power by ${a.amount} for this battle.`
    case 'weaken':
      return `Cuts the opponent's G-Power by ${a.amount} for this battle. Knocked down to 200 G or less, it is defeated.`
    case 'drain':
      return `Steals ${a.amount}G from the opponent for this battle: they lose it, you gain it.`
    case 'shield':
      return `Nullify: cancels the opponent's last ability card; its G change is undone.`
    case 'finisher':
      return `After two other ability cards in the same battle: wins the battle outright.`
  }
}
