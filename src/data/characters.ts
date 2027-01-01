/** Showroom profiles of the series' main characters (keyed like CHARACTERS in profile/avatar). */
export interface CharacterInfo {
  role: string
  story: string
  strengths: string[]
  weaknesses: string[]
  style: string
}

export const CHARACTER_INFO: Record<string, CharacterInfo> = {
  jett: {
    role: 'Street brawler · the crew’s spark',
    story:
      'Jett learned to brawl on rooftop courts by the harbour, where the loser carries everyone’s gear home. One night a scorched ball rolled to a stop at his feet and would not leave: Embral had picked its partner. They have been loud, late and very hard to beat ever since.',
    strengths: ['At his best when he is behind', 'Huge single-turn Ignis boosts', 'Reads a throw faster than anyone in the crew'],
    weaknesses: ['Says yes to every challenge', 'Spends his best cards early', 'Cannot sit still through a long battle'],
    style: 'All-in: one big turn, played with a grin.',
  },
  runo: {
    role: 'Solis brawler · the team’s fighter',
    story:
      'She helps run her parents’ restaurant and brawls with fierce determination. With Scarion she proves time and again that a Solis brawler can hit as hard as anyone.',
    strengths: ['Fierce and competitive', 'Strong boosts and protective abilities', 'Keeps the team honest'],
    weaknesses: ['Quick temper', 'Lets feelings cloud her judgement'],
    style: 'Balanced: protects Scarion, then strikes back hard.',
  },
  marucho: {
    role: 'The team’s strategist',
    story:
      'The youngest Battle Brawler and heir to a wealthy family. Marucho studies every brawl like a puzzle and backs his friends with resources and analysis, while Tidevane keeps him on his toes.',
    strengths: ['Brilliant tactician who reads opponents', 'Calm under pressure', 'Clever Maris tricks'],
    weaknesses: ['Doubts himself', 'Struggles when a plan falls apart', 'Tidevane can be unpredictable'],
    style: 'Tactical: weakens and outthinks the opponent.',
  },
  shun: {
    role: 'Former number-one ranked brawler',
    story:
      'Trained in ninja arts by his grandfather, Shun once topped the Bakugan rankings. He is quiet and prefers to brawl alone, but Aeryx and his friends teach him the value of the team.',
    strengths: ['Lightning-fast reactions', 'Cool-headed and precise', 'Masters Zephyr speed and evasion'],
    weaknesses: ['Lone wolf who keeps people at a distance', 'Too proud to ask for help'],
    style: 'Speed: strikes first and never stays in one place.',
  },
  julie: {
    role: 'Terra brawler · the team’s cheerleader',
    story:
      'Upbeat and full of energy, Julie brawls with Cragmaul, the sturdiest Bakugan of the group. Her positivity lifts the team when things look darkest.',
    strengths: ['Unshakeable positivity', 'Cragmaul’s heavy defence and power', 'Never takes a defeat to heart'],
    weaknesses: ['Easily distracted', 'Can be overconfident'],
    style: 'Defensive: soaks up attacks, then crushes with raw power.',
  },
  alice: {
    role: 'Umbra brawler from Russia',
    story:
      'A gentle, clever girl who lives with her grandfather, a Bakugan researcher. She is caring and shy — and carries a secret tied to the Umbra attribute and the masked brawler Masquerade.',
    strengths: ['Kind and perceptive', 'Deep knowledge of Bakugan science', 'Calm, careful brawling'],
    weaknesses: ['Shy and reluctant to fight', 'Burdened by a hidden secret'],
    style: 'Careful: patient Umbra plays that turn the opponent’s power against them.',
  },
  klaus: {
    role: 'Maris brawler · ranked among the world’s best',
    story:
      'A refined, wealthy German brawler who was once second in the world rankings, until Jett beat him. He treasures his partner Thalgrim like family. Brainwashed by Masquerade, he turned on the Battle Brawlers, then broke free after losing and helps them whenever he is needed.',
    strengths: ['Elegant, precise strategy', 'Deep bond with Thalgrim', 'Experience from the top of the rankings'],
    weaknesses: ['Proud and a little vain', 'Was easily turned by Masquerade'],
    style: 'Graceful: Maris tricks that wear the opponent down.',
  },
  shuji: {
    role: 'Big-talking brawler from Jett’s neighbourhood',
    story:
      'A loud, stubborn brawler who keeps losing and keeps switching attributes, blaming the ones he lost with as “defective”. He started out with Terra Bakugan and never settles on one for long.',
    strengths: ['Never short of confidence', 'Tries every attribute', 'Hits hard when he gets going'],
    weaknesses: ['No real plan', 'Blames his Bakugan instead of learning', 'Gives up on an attribute too soon'],
    style: 'Brute force: all-out attacks and little defence.',
  },
  masquerade: {
    role: 'The masked Umbra brawler',
    story:
      'A mysterious brawler in a mask who sends defeated Bakugan to the Doom Dimension. Masquerade brawls with Noxaris and the dreaded Doom Card, and his true identity is the series’ great mystery.',
    strengths: ['Ruthless, flawless strategy', 'Devastating Umbra ability chains', 'Noxaris’s raw power'],
    weaknesses: ['Arrogance', 'Underestimates the bond between brawler and Bakugan'],
    style: 'Relentless: drains the opponent and finishes with overwhelming force.',
  },
}
