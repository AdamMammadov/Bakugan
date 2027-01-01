/** Showroom profiles of the game's brawlers (keyed like CHARACTERS in profile/avatar). */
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
  piper: {
    role: 'Solis brawler · first one awake',
    story:
      'Piper works the early delivery round on a bicycle that is older than she is, and knows every shortcut in the city. Scarion dropped into her bag one grey morning and lit up the whole street. She has not had a quiet delivery since, and she would not want one.',
    strengths: ['Never loses heart, whatever the score', 'Shields Scarion, then hits back twice as hard', 'Knows a dozen ways round any Gate Card'],
    weaknesses: ['Talks through her own plans out loud', 'Rushes the last throw when the crowd is cheering'],
    style: 'Bright and quick: hold the line, then flash back.',
  },
  otto: {
    role: 'The youngest of them all',
    story:
      'Otto was collecting shells after a storm when one of them opened and looked back at him. He asked Tidevane forty-one questions before lunch and wrote every answer in a notebook he keeps in his satchel. Older brawlers go easy on him exactly once.',
    strengths: ['Remembers every card he has ever seen', 'Asks the one question nobody thought of', 'Patient far beyond his years'],
    weaknesses: ['Loses his place when he is hurried', 'His hat slides over his eyes at the worst moments', 'Has to be home by eight'],
    style: 'Curious: small tricks that turn into a tide.',
  },
  soren: {
    role: 'Glider pilot · strikes from above',
    story:
      'Soren lives where the road ends, in a hut full of sails and string, and comes down to the valley only when the wind is wrong. Aeryx flew beside his glider for a whole summer before either of them said a word. They still do not say many.',
    strengths: ['Sees the throw before the arm moves', 'Nothing rattles him', 'Turns a narrow chance into a clean hit'],
    weaknesses: ['Would rather lose alone than ask for help', 'Drifts off when a battle turns slow'],
    style: 'Speed: one line, one strike, gone.',
  },
  brynn: {
    role: 'Engine-maker · the strongest arm in the crew',
    story:
      'Brynn repairs quarry engines with her brothers and can tell what is wrong with one by putting a hand on it. She dug Cragmaul out of a fallen wall with a borrowed pickaxe, apologised for the noise, and the two have been building each other up ever since.',
    strengths: ['Cannot be pushed off a Gate Card', 'Fixes a losing battle one piece at a time', 'Laughs at her own defeats'],
    weaknesses: ['Too trusting of anyone who says please', 'Slow to change a plan that is already half built'],
    style: 'Solid: take the blow, then bring the wall down.',
  },
  nell: {
    role: 'Night librarian · speaks last, and quietly',
    story:
      'Nell keeps the lamps in a library that is open after dark, and reads whatever the day has left behind. Vesperoth had been asleep on the top shelf for longer than the building has stood. She dusted it off, it opened one wing, and neither of them was lonely again.',
    strengths: ['Notices what everyone else missed', 'Turns an opponent’s own strength against them', 'Never repeats a mistake'],
    weaknesses: ['Would rather not be looked at', 'Waits for the perfect moment a little too long'],
    style: 'Careful: one soft move after another, until the lights are out.',
  },
  desmond: {
    role: 'Retired sea captain · the old master',
    story:
      'Desmond commanded ships for thirty years and lost none. On his last voyage something vast swam under the keel for nine nights and brought them through the ice; on the tenth he put out his hand and Thalgrim came to it. He teaches the young ones now, and still wins more often than is polite.',
    strengths: ['Plans the whole battle before the first throw', 'Calm in any weather', 'Thirty years of reading people'],
    weaknesses: ['Too courteous to finish a weaker rival quickly', 'Distrusts anything invented this century'],
    style: 'Graceful: give a little water, then take the whole shore.',
  },
  dex: {
    role: 'Night-shift brawler · bets on himself',
    story:
      'Dex sleeps through mornings, sews his own clothes badly and wins most of his meals in cellar brawls. Arakhron came down on a thread in front of his nose at four in the morning; he was too tired to be afraid, and it has respected him ever since.',
    strengths: ['No one can guess his next move, himself included', 'Lays traps three turns deep', 'Plays best when he is exhausted'],
    weaknesses: ['Cannot resist a stupid risk', 'Forgets his own traps', 'Owes money to half the arena'],
    style: 'Crooked: let them walk in, then pull the thread.',
  },
  varek: {
    role: 'The one they all have to beat',
    story:
      'Nobody knows where Varek Lorne learned to brawl, only that he has not lost in years and has never said well played. He chose Noxaris because it would not bow to him, and it stays because he has never asked it to. He is waiting for someone who can make him take a step back.',
    strengths: ['Wastes nothing: not a card, not a word', 'Noxaris’s raw power under perfect control', 'Reads fear like a page'],
    weaknesses: ['Does not believe anyone can surprise him', 'Has no one to call when it goes wrong'],
    style: 'Relentless: drains the opponent, and finishes without hurry.',
  },
}
