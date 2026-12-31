import { useEffect, useRef, useState } from 'react'
import {
  act,
  aiForTier,
  chooseAction,
  chooseGate,
  chooseThrow,
  nextBattle,
  resolveBattle,
  setGate,
  startBattle,
  throwBakugan,
  throwerOf,
  type AiLevel,
  type BattleState,
} from '../battle/engine'
import { abilitiesOf, BAKUGAN, type Entrant, formBrawlG } from '../data/bakugan'
import { gateDeck } from '../data/gates'
import { CHARACTER_BY_ID } from '../profile/avatar'
import { BOTS, botNow, botTeam, type BotBrawler } from '../profile/bots'
import { rankScore, tierOf } from '../profile/useProfiles'
import { useGame } from '../store/useGame'
import { Brawl, type BrawlerSide } from './ArenaScreen'

/** The result stays up this long before the next live match starts. */
const NEXT_MATCH_MS = 6000

interface LiveMatch {
  id: number
  teams: readonly [Entrant[], Entrant[]]
  brawlers: [BrawlerSide, BrawlerSide]
  viewers: number
  /** Tuned into part-way: the match as it stands (a battle or two already played), or undefined from the start. */
  joinAt?: BattleState
}

let matchId = 0

/** A bot's team as it brawls: its Bakugan with as many cards as its rating has unlocked. */
function teamOf(bot: BotBrawler): Entrant[] {
  const cards = 3 + Math.floor(bot.rating / 800)
  return botTeam(bot).map(({ id, form }) => {
    const bakugan = BAKUGAN.find((b) => b.id === id)!
    return {
      bakugan,
      form,
      cards: abilitiesOf(bakugan, form)
        .slice(0, cards)
        .map((a) => a.id),
    }
  })
}

/** Both teams at one G-Power, Bakugan by Bakugan, as in every match: no strong side against a weak one. */
function levelled(a: Entrant[], b: Entrant[]): [Entrant[], Entrant[]] {
  const g = (t: Entrant[], i: number) => formBrawlG(t[i % t.length])
  const at = (t: Entrant[]) =>
    t.map((e, i) => ({ ...e, bonusG: Math.round((g(a, i) + g(b, i)) / 20) * 10 - formBrawlG(e) }))
  return [at(a), at(b)]
}

function sideOf(bot: BotBrawler): BrawlerSide {
  const c = CHARACTER_BY_ID[bot.characterId]
  const rank = tierOf(rankScore(bot))
  return {
    name: bot.name,
    tag: `${rank.rank.toUpperCase()} · ${bot.rating} BR`,
    avatar: { kind: 'preset', id: bot.characterId },
    parts: c.parts,
    model: c.model,
    voice: c.voice,
    ai: aiForTier(rank.index),
    hsp: rankScore(bot),
  }
}

/**
 * The match the two brawlers have been playing since before the player tuned in: `battles` whole battles played off
 * screen with their own AI, stopped between two battles (or undefined if it would already be over by then).
 */
function playedSoFar(teams: readonly [Entrant[], Entrant[]], ai: [AiLevel, AiLevel], battles: number) {
  let s: BattleState = startBattle(teams[0], teams[1], [gateDeck(teams[0]), gateDeck(teams[1])], Math.random() < 0.5 ? 0 : 1)
  for (let guard = 0; s.results.length < battles && s.winner === null && s.phase !== 'over' && guard < 3000; guard++) {
    if (s.phase === 'set') {
      const pick = chooseGate(s, ai[s.setter])
      s = setGate(s, pick.member, pick.gate)
    }
    else if (s.phase === 'throw') {
      const side = throwerOf(s)
      if (side === null) break
      s = throwBakugan(s, side, chooseThrow(s, side, ai[side]))
    } else if (s.phase === 'battle') s = act(s, chooseAction(s, ai[s.duel!.turn])).state
    else if (s.phase === 'clash') s = resolveBattle(s).state
    else if (s.phase === 'result') s = nextBattle(s)
  }
  if (s.phase === 'result') s = nextBattle(s)
  return s.winner === null && s.phase === 'set' && s.results.length === battles ? s : undefined
}

/** Two CPU brawlers close in the rankings (as they stand now), picked at random. */
function liveMatch(tuneIn = false): LiveMatch {
  const now = Date.now()
  const ranked = BOTS.map((bot) => botNow(bot, now)).sort((a, b) => rankScore(b) - rankScore(a))
  const i = Math.floor(Math.random() * (ranked.length - 1))
  const j = Math.min(ranked.length - 1, i + 1 + Math.floor(Math.random() * 3))
  const [a, b] = Math.random() < 0.5 ? [ranked[i], ranked[j]] : [ranked[j], ranked[i]]
  // stronger brawlers draw a bigger crowd
  const viewers = Math.round(300 + ((a.rating + b.rating) / 2) * (0.8 + Math.random() * 0.6))
  const sideB = sideOf(b)
  // two CPU brawlers playing the same character still sound different
  if (a.characterId === b.characterId) sideB.voice = { ...sideB.voice, id: b.name }
  const teams = levelled(teamOf(a), teamOf(b))
  const brawlers: [BrawlerSide, BrawlerSide] = [sideOf(a), sideB]
  // tuning in, the match is usually under way already (one or two battles in); the next one starts from the top
  const joinAt =
    tuneIn && Math.random() < 0.8
      ? playedSoFar(teams, [brawlers[0].ai!, brawlers[1].ai!], 1 + Math.floor(Math.random() * 2))
      : undefined
  return { id: ++matchId, teams, brawlers, viewers, joinAt }
}

/**
 * Watch live: CPU brawlers' matches, one after another, until the player leaves. Nothing is recorded. The first one is
 * usually under way already when the player tunes in.
 */
export function LiveScreen() {
  const go = useGame((s) => s.go)
  const from = useGame((s) => s.liveFrom)
  const [match, setMatch] = useState(() => liveMatch(true))
  const [viewers, setViewers] = useState(match.viewers)
  const next = useRef(0)

  // the audience comes and goes a little
  useEffect(() => {
    const t = window.setInterval(() => setViewers((v) => Math.max(40, Math.round(v * (0.97 + Math.random() * 0.065)))), 2500)
    return () => {
      clearInterval(t)
      clearTimeout(next.current)
    }
  }, [])

  return (
    <Brawl
      key={match.id}
      teams={match.teams}
      brawlers={match.brawlers}
      joinAt={match.joinAt}
      live
      onLeave={() => go(from)}
      onOver={() => {
        next.current = window.setTimeout(() => {
          const m = liveMatch()
          setMatch(m)
          setViewers(m.viewers)
        }, NEXT_MATCH_MS)
      }}
      badge={
        <div className="font-display mb-2 flex items-center gap-2 rounded-full border border-red-500/60 bg-black/70 px-3 py-1 text-[10px] tracking-[0.16em]">
          <span className="h-2 w-2 animate-pulse rounded-full bg-red-500 shadow-[0_0_8px_#ef4444]" />
          <span className="font-bold text-red-400">LIVE</span>
          <span className="text-white/70">👁 {viewers.toLocaleString('en')}</span>
        </div>
      }
    />
  )
}
