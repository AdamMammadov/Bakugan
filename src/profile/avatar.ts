import type { ElementId } from '../data/elements'

/** Parts of the drawn avatar; every field picks one option from the lists below. */
export interface AvatarParts {
  skin: string
  hair: HairStyle
  hairColor: string
  eyes: EyeStyle
  eyeColor: string
  outfit: string
  accessory: Accessory
}

export type HairStyle = 'spiky' | 'twintails' | 'bowl' | 'ponytail' | 'long' | 'short' | 'swept' | 'bald'
export type EyeStyle = 'bright' | 'sharp' | 'calm' | 'happy'
export type Accessory =
  | 'none'
  | 'glasses'
  | 'mask'
  | 'goggles'
  | 'headband'
  | 'cap'
  | 'visor'
  | 'crown'
  | 'halo'
  | 'horns'
  | 'laurel'

/**
 * How a player looks: a series character or a drawn avatar (their look in the 3D arena), optionally with their
 * own photo as the round portrait everywhere in 2D.
 */
export type Avatar =
  | { kind: 'preset'; id: string; photo?: string }
  | { kind: 'custom'; parts: AvatarParts; photo?: string }
  /** Old saves only: a photo with no look. Profiles are moved to a preset with `photo` (useProfiles v7). */
  | { kind: 'photo'; dataUrl: string }

/** A look without the photo. */
export type Look = { kind: 'preset'; id: string } | { kind: 'custom'; parts: AvatarParts }

export const SKINS = ['#ffe0c7', '#f6cfae', '#e8b48f', '#c98e66', '#9a6646', '#6b4430']
export const HAIR_STYLES: HairStyle[] = ['spiky', 'twintails', 'bowl', 'ponytail', 'long', 'short', 'swept', 'bald']
export const HAIR_COLORS = [
  '#4a2a1a',
  '#1a1a22',
  '#f0d060',
  '#f3e6a0',
  '#3fb8b0',
  '#d8dce6',
  '#e07a2a',
  '#c8262b',
  '#2a62c8',
  '#7a3ab8',
  '#e870a8',
  '#3a8a4a',
]
export const EYE_STYLES: EyeStyle[] = ['bright', 'sharp', 'calm', 'happy']
export const EYE_COLORS = ['#5a3220', '#2a62c8', '#2c8a4a', '#7a3ab8', '#c8262b', '#1a1a22', '#c89a20']
export const OUTFITS = ['#c8262b', '#2a62c8', '#2c8a4a', '#f2c230', '#6a3a9a', '#e8e8f0', '#e870a8', '#c8761e', '#22252e']
export const ACCESSORIES: Accessory[] = [
  'none',
  'glasses',
  'mask',
  'goggles',
  'headband',
  'cap',
  'visor',
  'crown',
  'halo',
  'horns',
  'laurel',
]
/** Accessories that must be earned in the Season Pass first. */
export const LOCKED_ACCESSORIES: Accessory[] = ['visor', 'crown', 'halo', 'horns', 'laurel']

/** The game's own brawlers. */
export interface Character {
  id: string
  name: string
  element: ElementId
  /** Their partner (its name). */
  bakugan: string
  parts: AvatarParts
  /** Portrait rendered from the character's game model, when we have one. */
  image?: string
  /** 3D model (arms split off at the shoulders as `armL` / `armR`) used on the battlefield. */
  model?: string
  /** How the brawler sounds when calling out in battle. */
  voice: Voice
}

/** A brawler's speaking voice: a female or male browser voice, pitched for the character. */
export interface Voice {
  female: boolean
  pitch: number
  rate?: number
}

/** Used for a self-made avatar or a photo, whose voice we cannot know. */
export const DEFAULT_VOICE: Voice = { female: false, pitch: 1 }

export const CHARACTERS: Character[] = [
  {
    id: 'jett',
    name: 'Jett Marlow',
    element: 'pyrus',
    bakugan: 'Embral',
    image: 'characters/jett.webp',
    model: 'models/brawlers/jett.glb',
    voice: { female: false, pitch: 1.05, rate: 1.12 },
    parts: {
      skin: '#f6cfae',
      hair: 'spiky',
      hairColor: '#1a1a22',
      eyes: 'bright',
      eyeColor: '#c89a20',
      outfit: '#22252e',
      accessory: 'none',
    },
  },
  {
    id: 'piper',
    name: 'Piper Lowe',
    element: 'haos',
    bakugan: 'Scarion',
    image: 'characters/piper.webp',
    model: 'models/brawlers/piper.glb',
    voice: { female: true, pitch: 1.22, rate: 1.12 },
    parts: {
      skin: '#9a6646',
      hair: 'long',
      hairColor: '#f0d060',
      eyes: 'happy',
      eyeColor: '#2c8a4a',
      outfit: '#f2c230',
      accessory: 'headband',
    },
  },
  {
    id: 'otto',
    name: 'Otto Finley',
    element: 'aquos',
    bakugan: 'Tidevane',
    image: 'characters/otto.webp',
    model: 'models/brawlers/otto.glb',
    voice: { female: false, pitch: 1.45, rate: 1.04 },
    parts: {
      skin: '#ffe0c7',
      hair: 'short',
      hairColor: '#4a2a1a',
      eyes: 'happy',
      eyeColor: '#2a62c8',
      outfit: '#2a62c8',
      accessory: 'cap',
    },
  },
  {
    id: 'soren',
    name: 'Soren Vale',
    element: 'ventus',
    bakugan: 'Aeryx',
    image: 'characters/soren.webp',
    model: 'models/brawlers/soren.glb',
    voice: { female: false, pitch: 0.9, rate: 0.96 },
    parts: {
      skin: '#e8b48f',
      hair: 'swept',
      hairColor: '#3a8a4a',
      eyes: 'sharp',
      eyeColor: '#2c8a4a',
      outfit: '#e8e8f0',
      accessory: 'none',
    },
  },
  {
    id: 'brynn',
    name: 'Brynn Calder',
    element: 'subterra',
    bakugan: 'Cragmaul',
    image: 'characters/brynn.webp',
    model: 'models/brawlers/brynn.glb',
    voice: { female: true, pitch: 1.0, rate: 1.06 },
    parts: {
      skin: '#e8b48f',
      hair: 'ponytail',
      hairColor: '#e07a2a',
      eyes: 'bright',
      eyeColor: '#2c8a4a',
      outfit: '#c8761e',
      accessory: 'none',
    },
  },
  {
    id: 'nell',
    name: 'Nell Ashby',
    element: 'darkus',
    bakugan: 'Vesperoth',
    image: 'characters/nell.webp',
    model: 'models/brawlers/nell.glb',
    voice: { female: true, pitch: 1.3, rate: 0.9 },
    parts: {
      skin: '#ffe0c7',
      hair: 'long',
      hairColor: '#d8dce6',
      eyes: 'calm',
      eyeColor: '#7a3ab8',
      outfit: '#6a3a9a',
      accessory: 'glasses',
    },
  },
  {
    id: 'desmond',
    name: 'Desmond Hale',
    element: 'aquos',
    bakugan: 'Thalgrim',
    image: 'characters/desmond.webp',
    model: 'models/brawlers/desmond.glb',
    voice: { female: false, pitch: 0.74, rate: 0.92 },
    parts: {
      skin: '#6b4430',
      hair: 'long',
      hairColor: '#d8dce6',
      eyes: 'calm',
      eyeColor: '#2a62c8',
      outfit: '#2a62c8',
      accessory: 'none',
    },
  },
  {
    id: 'dex',
    name: 'Dex Harlan',
    element: 'darkus',
    bakugan: 'Arakhron',
    image: 'characters/dex.webp',
    model: 'models/brawlers/dex.glb',
    voice: { female: false, pitch: 1.12, rate: 1.1 },
    parts: {
      skin: '#ffe0c7',
      hair: 'spiky',
      hairColor: '#c8262b',
      eyes: 'sharp',
      eyeColor: '#c89a20',
      outfit: '#22252e',
      accessory: 'none',
    },
  },
  {
    id: 'varek',
    name: 'Varek Lorne',
    element: 'darkus',
    bakugan: 'Noxaris',
    image: 'characters/varek.webp',
    model: 'models/brawlers/varek.glb',
    voice: { female: false, pitch: 0.6, rate: 0.88 },
    parts: {
      skin: '#ffe0c7',
      hair: 'long',
      hairColor: '#1a1a22',
      eyes: 'sharp',
      eyeColor: '#c8262b',
      outfit: '#22252e',
      accessory: 'none',
    },
  },
]

/** Characters that left the game, and who stands in for them (old saves still name them). */
const REPLACED: Record<string, string> = {
  dan: 'jett',
  runo: 'piper',
  marucho: 'otto',
  shun: 'soren',
  julie: 'brynn',
  alice: 'nell',
  klaus: 'desmond',
  shuji: 'dex',
  masquerade: 'varek',
}

/** Every character by id; the id of one that left the game finds the one who took their place. */
export const CHARACTER_BY_ID = Object.fromEntries([
  ...CHARACTERS.map((c) => [c.id, c]),
  ...Object.entries(REPLACED).map(([old, id]) => [old, CHARACTERS.find((c) => c.id === id)!]),
]) as Record<string, Character>

export const DEFAULT_PARTS: AvatarParts = CHARACTERS[0].parts

/** The player's own portrait photo, if they added one. */
export const photoOf = (a: Avatar) => (a.kind === 'photo' ? a.dataUrl : a.photo)

/** The look of an avatar (an old photo-only one takes the series character of the player's attribute). */
export function lookOf(a: Avatar, element: ElementId): Look {
  if (a.kind === 'photo') return { kind: 'preset', id: botCharacter(element).id }
  return a.kind === 'preset' ? { kind: 'preset', id: REPLACED[a.id] ?? a.id } : { kind: 'custom', parts: a.parts }
}

/** An avatar in the current shape: an old photo-only one becomes a series character with that photo. */
export const normalizeAvatar = (a: Avatar, element: ElementId): Avatar => {
  const photo = photoOf(a)
  return photo ? { ...lookOf(a, element), photo } : lookOf(a, element)
}

/** Size of a saved portrait photo (px, square: it is always shown in a round frame). */
export const PHOTO_SIZE = 320

/** Cuts the square `side` × `side` at (`x`, `y`) out of an image as a small JPEG that fits in localStorage. */
export function cropPhoto(img: HTMLImageElement, x: number, y: number, side: number, size = PHOTO_SIZE) {
  const canvas = document.createElement('canvas')
  canvas.width = canvas.height = size
  const g = canvas.getContext('2d')!
  // a dark ground where the square reaches past the photo's edge
  g.fillStyle = '#07080d'
  g.fillRect(0, 0, size, size)
  g.imageSmoothingQuality = 'high'
  g.drawImage(img, x, y, side, side, 0, 0, size, size)
  return canvas.toDataURL('image/jpeg', 0.88)
}

/** The series character a bot brawler plays as, chosen by its lead Bakugan's attribute. */
const BOT_FOR: Record<ElementId, string> = {
  pyrus: 'jett',
  aquos: 'otto',
  subterra: 'brynn',
  ventus: 'soren',
  haos: 'piper',
  darkus: 'varek',
}
export const botCharacter = (element: ElementId) => CHARACTER_BY_ID[BOT_FOR[element]]

/**
 * The CPU brawler who brings this Bakugan: the one whose partner it is (Thalgrim → Desmond, Arakhron →
 * Dex), otherwise a random brawler of the attribute, so Nell, Dex and the
 * rest all show up. `avoid` is the player's own character, so nobody brawls against themselves.
 */
export function opponentCharacter(bakugan: { name: string; element: ElementId }, avoid?: string): Character {
  const own = CHARACTERS.find((c) => c.bakugan === bakugan.name)
  if (own && own.id !== avoid) return own
  const pool = CHARACTERS.filter((c) => c.element === bakugan.element && c.id !== avoid)
  const list = pool.length ? pool : CHARACTERS.filter((c) => c.id !== avoid)
  return list[Math.floor(Math.random() * list.length)]
}
