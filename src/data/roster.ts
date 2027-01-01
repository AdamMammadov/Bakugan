import type { Bakugan } from './bakugan'

/**
 * Every Bakugan in the game: 24 of its own, four of each attribute, each with one evolution and seven cards for each
 * of its forms. Their models are in bakugan.ts, the cards' fair amounts in balance.ts.
 */
export const ROSTER: Bakugan[] = [
  {
    "id": "embral",
    "name": "Embral",
    "element": "pyrus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 380,
    "brawlG": 480,
    "description": "A fire dragon clad in obsidian armour split by glowing lava cracks, with a crown of flame on its head and a tail that ends in fire. When it spreads its wings, veins of magma light up across them.",
    "abilities": [
      {
        "id": "crownfire-surge",
        "name": "Crownfire Surge",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "The crown of flame on Embral's head blazes up: adds 200 G to Embral.",
        "estimated": true
      },
      {
        "id": "obsidian-lavaguard",
        "name": "Obsidian Lavaguard",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Embral closes its lava-cracked armour round itself: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "ashwing-smother",
        "name": "Ashwing Smother",
        "type": "weaken",
        "amount": 150,
        "effect": "fireball",
        "description": "One beat of Embral's wings drops a rain of hot ash on the opponent: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "cinderheart-siphon",
        "name": "Cinderheart Siphon",
        "type": "drain",
        "amount": 150,
        "effect": "flameWave",
        "description": "The flame on Embral's tail draws the heat out of the opponent: transfers 150 G from the opponent to Embral.",
        "estimated": true
      },
      {
        "id": "gatemelt-blaze",
        "name": "Gatemelt Blaze",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "Embral melts the Gate Card under it into glowing magma and rises on its heat: adds 150 G to Embral.",
        "estimated": true
      },
      {
        "id": "veinflare-burst",
        "name": "Veinflare Burst",
        "type": "attack",
        "amount": 150,
        "effect": "flameWave",
        "description": "The magma veins in Embral's wings flare white-hot and burst over the opponent.",
        "estimated": true
      },
      {
        "id": "ember-cataclysm",
        "name": "Ember Cataclysm",
        "type": "attack",
        "amount": 200,
        "effect": "fireball",
        "description": "Embral gathers every ember of its power into one blast of white fire over the opponent.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Embral",
        "series": "Original",
        "gPower": 380
      },
      {
        "name": "Pyroclast Embral",
        "series": "Original",
        "gPower": 620,
        "abilities": [
          {
            "id": "pyroclast-crown",
            "name": "Pyroclast Crown",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "The crown of fire on Pyroclast Embral's helmet roars up white-hot: adds 250 G to Pyroclast Embral.",
            "estimated": true
          },
          {
            "id": "obsidian-bastion",
            "name": "Obsidian Bastion",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Pyroclast Embral locks its spiked obsidian plates together: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "ashstorm-wings",
            "name": "Ashstorm Wings",
            "type": "weaken",
            "amount": 200,
            "effect": "fireball",
            "description": "Its great wings beat a storm of burning ash over the opponent: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "magma-heart-siphon",
            "name": "Magma Heart Siphon",
            "type": "drain",
            "amount": 200,
            "effect": "flameWave",
            "description": "The magma heart in its chest draws the opponent's heat into it: transfers 200 G from the opponent to Pyroclast Embral.",
            "estimated": true
          },
          {
            "id": "caldera-rising",
            "name": "Caldera Rising",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "The ground under Pyroclast Embral cracks open into a glowing caldera and lifts it on its heat: adds 200 G to Pyroclast Embral.",
            "estimated": true
          },
          {
            "id": "lava-vein-lash",
            "name": "Lava Vein Lash",
            "type": "attack",
            "amount": 200,
            "effect": "flameWave",
            "description": "The glowing veins in its wings burst into whips of lava that lash the opponent.",
            "estimated": true
          },
          {
            "id": "pyroclastic-surge",
            "name": "Pyroclastic Surge",
            "type": "attack",
            "amount": 250,
            "effect": "fireball",
            "description": "Pyroclast Embral looses a rolling avalanche of fire, ash and molten rock over the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "tidevane",
    "name": "Tidevane",
    "element": "aquos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 340,
    "brawlG": 440,
    "description": "A sea dragon knight from the deep, its navy hide dotted with pale spots like stars over night water. It wears blue-steel armour lit by glowing tide-lines, spreads wings like a manta ray's and holds a golden trident whose prongs burn with blue water-fire. Evolved, it trades its legs for a great sea serpent's coils and raises a webbed hood behind its head.",
    "abilities": [
      {
        "id": "riptide-rising",
        "name": "Riptide Rising",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "The sea rises in a wall behind Tidevane and lifts it up: adds 200 G to Tidevane.",
        "estimated": true
      },
      {
        "id": "pearlsteel-bulwark",
        "name": "Pearlsteel Bulwark",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Tidevane closes its blue-steel armour round itself: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "undertow-snare",
        "name": "Undertow Snare",
        "type": "weaken",
        "amount": 150,
        "effect": "waterJet",
        "description": "A cold undertow wraps the opponent's legs and drags at it: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "mantawing-siphon",
        "name": "Mantawing Siphon",
        "type": "drain",
        "amount": 150,
        "effect": "waterSphere",
        "description": "Tidevane's manta wings draw the opponent's strength away like an ebbing tide: transfers 150 G from the opponent to Tidevane.",
        "estimated": true
      },
      {
        "id": "abyssal-current",
        "name": "Abyssal Current",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "Tidevane rides a current up from the deep sea: adds 150 G to Tidevane.",
        "estimated": true
      },
      {
        "id": "trident-torrent",
        "name": "Trident Torrent",
        "type": "attack",
        "amount": 150,
        "effect": "waterSphere",
        "description": "Tidevane levels its trident and a torrent bursts from its three burning prongs at the opponent.",
        "estimated": true
      },
      {
        "id": "maelstrom-crown",
        "name": "Maelstrom Crown",
        "type": "attack",
        "amount": 200,
        "effect": "waterJet",
        "description": "Tidevane spins its trident over its head into a whirlpool that crashes down on the opponent.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Tidevane",
        "series": "Original",
        "gPower": 340
      },
      {
        "name": "Leviathan Tidevane",
        "series": "Original",
        "gPower": 560,
        "abilities": [
          {
            "id": "hood-of-the-deep",
            "name": "Hood of the Deep",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "The webbed hood behind Leviathan Tidevane's head flares wide and the sea answers it: adds 250 G to Leviathan Tidevane.",
            "estimated": true
          },
          {
            "id": "coiled-bulwark",
            "name": "Coiled Bulwark",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Leviathan Tidevane draws its coils round itself like a wall: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "crushing-depths",
            "name": "Crushing Depths",
            "type": "weaken",
            "amount": 200,
            "effect": "waterSphere",
            "description": "The weight of the deep sea closes round the opponent: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "serpents-undertow",
            "name": "Serpent's Undertow",
            "type": "drain",
            "amount": 200,
            "effect": "waterJet",
            "description": "Its tail sweeps the opponent's strength away on an undertow: transfers 200 G from the opponent to Leviathan Tidevane.",
            "estimated": true
          },
          {
            "id": "high-tide-ascendant",
            "name": "High Tide Ascendant",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "The tide-lines in its armour blaze and the water rises under its coils: adds 200 G to Leviathan Tidevane.",
            "estimated": true
          },
          {
            "id": "trident-whirlpool",
            "name": "Trident Whirlpool",
            "type": "attack",
            "amount": 200,
            "effect": "waterJet",
            "description": "It drives its burning trident into the ground and a whirlpool tears up under the opponent.",
            "estimated": true
          },
          {
            "id": "leviathans-deluge",
            "name": "Leviathan's Deluge",
            "type": "attack",
            "amount": 250,
            "effect": "waterSphere",
            "description": "Leviathan Tidevane rears to its full height and brings the whole deep sea down on the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "cragmaul",
    "name": "Cragmaul",
    "element": "subterra",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 420,
    "brawlG": 520,
    "description": "A four-legged beast of living rock, low and heavy. Bands of stone plate lie over its back like a shell, amber crystals grow in a ridge along its spine, and its tail ends in a maul studded with more of them. It carries a great nose horn, two brow horns and a shield of bone behind its head.",
    "abilities": [
      {
        "id": "bedrock-stance",
        "name": "Bedrock Stance",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "Cragmaul plants its four legs and the ground sets hard as bedrock under it: adds 200 G to Cragmaul.",
        "estimated": true
      },
      {
        "id": "shellwall",
        "name": "Shellwall",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Cragmaul draws its head in under its shell of rock plates: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "tremor-stomp",
        "name": "Tremor Stomp",
        "type": "weaken",
        "amount": 150,
        "effect": "quake",
        "description": "Cragmaul stamps, and the ground bucks under the opponent: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "crystal-leech",
        "name": "Crystal Leech",
        "type": "drain",
        "amount": 150,
        "effect": "quake",
        "description": "The crystals on its back draw the opponent's strength into their glow: transfers 150 G from the opponent to Cragmaul.",
        "estimated": true
      },
      {
        "id": "amber-core",
        "name": "Amber Core",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "The amber crystals along its spine light up from within: adds 150 G to Cragmaul.",
        "estimated": true
      },
      {
        "id": "horn-charge",
        "name": "Horn Charge",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "Cragmaul lowers its great nose horn and runs the opponent down.",
        "estimated": true
      },
      {
        "id": "maul-quake",
        "name": "Maul Quake",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "Cragmaul brings its crystal-studded tail maul down, and the shock splits the ground under the opponent.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Cragmaul",
        "series": "Original",
        "gPower": 420
      },
      {
        "name": "Monolith Cragmaul",
        "series": "Original",
        "gPower": 640,
        "abilities": [
          {
            "id": "monolith-stance",
            "name": "Monolith Stance",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "Monolith Cragmaul sets its four feet and stands as still as a mountain: adds 250 G to Monolith Cragmaul.",
            "estimated": true
          },
          {
            "id": "granite-bastion",
            "name": "Granite Bastion",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "The granite plates on its back lock together like a fortress wall: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "magma-fissure",
            "name": "Magma Fissure",
            "type": "weaken",
            "amount": 200,
            "effect": "quake",
            "description": "Its stamp splits the ground open and lava wells up round the opponent: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "amber-siphon",
            "name": "Amber Siphon",
            "type": "drain",
            "amount": 200,
            "effect": "quake",
            "description": "The amber crystals crowding its spine pull the opponent's strength into their glow: transfers 200 G from the opponent to Monolith Cragmaul.",
            "estimated": true
          },
          {
            "id": "lava-veins",
            "name": "Lava Veins",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "The cracks between its stone plates blaze with molten rock: adds 200 G to Monolith Cragmaul.",
            "estimated": true
          },
          {
            "id": "tusk-ram",
            "name": "Tusk Ram",
            "type": "attack",
            "amount": 200,
            "effect": "quake",
            "description": "Monolith Cragmaul lowers its horned head and drives its tusks into the opponent.",
            "estimated": true
          },
          {
            "id": "crystal-cataclysm",
            "name": "Crystal Cataclysm",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "It brings its crystal-crowned tail club down and the ground bursts into amber shards under the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "aeryx",
    "name": "Aeryx",
    "element": "ventus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 390,
    "brawlG": 490,
    "description": "A great bird of the high winds, green as a forest canopy, with a breast of pale down and a crest of long jade plumes swept back from its brow. Its eyes burn a cold cyan, and a leaf-shaped gem glows in the middle of its chest. Its wide wings fan out into long flight feathers, and a fan of tail feathers trails behind it.",
    "abilities": [
      {
        "id": "gale-crest",
        "name": "Gale Crest",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "Aeryx raises its jade crest and the wind gathers round it: adds 200 G to Aeryx.",
        "estimated": true
      },
      {
        "id": "feather-veil",
        "name": "Feather Veil",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Aeryx folds its great wings round itself: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "downdraft",
        "name": "Downdraft",
        "type": "weaken",
        "amount": 150,
        "effect": "tornado",
        "description": "One beat of its wings drives a crushing wind down on the opponent: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "leafstone-pull",
        "name": "Leafstone Pull",
        "type": "drain",
        "amount": 150,
        "effect": "tornado",
        "description": "The gem in its breast flares and draws the opponent's strength up on the wind: transfers 150 G from the opponent to Aeryx.",
        "estimated": true
      },
      {
        "id": "jade-eye",
        "name": "Jade Eye",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "Its cyan eyes find every gap in the opponent's guard: adds 150 G to Aeryx.",
        "estimated": true
      },
      {
        "id": "talon-dive",
        "name": "Talon Dive",
        "type": "attack",
        "amount": 150,
        "effect": "tornado",
        "description": "Aeryx folds its wings and drops on the opponent talons first.",
        "estimated": true
      },
      {
        "id": "cyclone-plume",
        "name": "Cyclone Plume",
        "type": "attack",
        "amount": 200,
        "effect": "tornado",
        "description": "Aeryx spins in the air and its flight feathers cut a cyclone through the opponent.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Aeryx",
        "series": "Original",
        "gPower": 390
      },
      {
        "name": "Tempest Aeryx",
        "series": "Original",
        "gPower": 590,
        "abilities": [
          {
            "id": "storm-crown",
            "name": "Storm Crown",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "The jade plumes of its crest stand up and the storm gathers round Tempest Aeryx: adds 250 G to Tempest Aeryx.",
            "estimated": true
          },
          {
            "id": "aegis-plumage",
            "name": "Aegis Plumage",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Tempest Aeryx closes its great wings round its armoured breast: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "crosswind-shear",
            "name": "Crosswind Shear",
            "type": "weaken",
            "amount": 200,
            "effect": "tornado",
            "description": "Its wings beat once each way and the crosswind tears at the opponent: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "heartstone-gale",
            "name": "Heartstone Gale",
            "type": "drain",
            "amount": 200,
            "effect": "tornado",
            "description": "The gem in its breastplate blazes and draws the opponent's strength up on the gale: transfers 200 G from the opponent to Tempest Aeryx.",
            "estimated": true
          },
          {
            "id": "eye-of-the-tempest",
            "name": "Eye of the Tempest",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "Its eyes burn cyan and the wind falls still round it: adds 200 G to Tempest Aeryx.",
            "estimated": true
          },
          {
            "id": "talon-strike",
            "name": "Talon Strike",
            "type": "attack",
            "amount": 200,
            "effect": "tornado",
            "description": "Tempest Aeryx drops on the opponent with its armoured talons.",
            "estimated": true
          },
          {
            "id": "three-plume-cyclone",
            "name": "Three-Plume Cyclone",
            "type": "attack",
            "amount": 250,
            "effect": "tornado",
            "description": "It spins on its three long tail plumes and a cyclone of blade-sharp feathers cuts through the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "scarion",
    "name": "Scarion",
    "element": "haos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 360,
    "brawlG": 460,
    "description": "A great beetle of light, low and heavy on six armoured legs. Pearl wing cases banded with gold cover its back, a twin pair of long curved horns arches forward from its shield, a short gold horn rises from its head, and its eyes glow a clear cyan.",
    "abilities": [
      {
        "id": "radiant-carapace",
        "name": "Radiant Carapace",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "Light gathers in the gold bands of its wing cases: adds 200 G to Scarion.",
        "estimated": true
      },
      {
        "id": "pearl-bulwark",
        "name": "Pearl Bulwark",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Scarion draws its legs in under its pearl armour: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "blinding-flare",
        "name": "Blinding Flare",
        "type": "weaken",
        "amount": 150,
        "effect": "lightBeam",
        "description": "Its eyes flare and the opponent is dazzled: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "sun-siphon",
        "name": "Sun Siphon",
        "type": "drain",
        "amount": 150,
        "effect": "lightBeam",
        "description": "The light drains out of the opponent into Scarion's armour: transfers 150 G from the opponent to Scarion.",
        "estimated": true
      },
      {
        "id": "gilded-shell",
        "name": "Gilded Shell",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "Its gold trim burns bright as noon: adds 150 G to Scarion.",
        "estimated": true
      },
      {
        "id": "horn-lift",
        "name": "Horn Lift",
        "type": "attack",
        "amount": 150,
        "effect": "lightBeam",
        "description": "Scarion gets its horns under the opponent and heaves it up.",
        "estimated": true
      },
      {
        "id": "twin-arc-crush",
        "name": "Twin Arc Crush",
        "type": "attack",
        "amount": 200,
        "effect": "lightBeam",
        "description": "Scarion brings its twin curved horns down together and crushes the opponent between them.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Scarion",
        "series": "Original",
        "gPower": 360
      },
      {
        "name": "Zenith Scarion",
        "series": "Original",
        "gPower": 610,
        "abilities": [
          {
            "id": "zenith-crown",
            "name": "Zenith Crown",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "The cyan crystals crowning its back blaze like the noon sun: adds 250 G to Zenith Scarion.",
            "estimated": true
          },
          {
            "id": "bronze-bastion",
            "name": "Bronze Bastion",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Zenith Scarion folds its bronze wing cases down over its six legs: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "prism-glare",
            "name": "Prism Glare",
            "type": "weaken",
            "amount": 200,
            "effect": "lightBeam",
            "description": "Light splits through its crystal crest and floods the opponent's eyes: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "solar-siphon",
            "name": "Solar Siphon",
            "type": "drain",
            "amount": 200,
            "effect": "lightBeam",
            "description": "The glow between its armour plates draws the opponent's strength into it: transfers 200 G from the opponent to Zenith Scarion.",
            "estimated": true
          },
          {
            "id": "noon-radiance",
            "name": "Noon Radiance",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "Its eyes burn cyan and every gold band of its armour lights up: adds 200 G to Zenith Scarion.",
            "estimated": true
          },
          {
            "id": "gilded-charge",
            "name": "Gilded Charge",
            "type": "attack",
            "amount": 200,
            "effect": "lightBeam",
            "description": "Zenith Scarion lowers its gold horn and charges the opponent on its six clawed legs.",
            "estimated": true
          },
          {
            "id": "beaded-arc-strike",
            "name": "Beaded Arc Strike",
            "type": "attack",
            "amount": 250,
            "effect": "lightBeam",
            "description": "It swings its great beaded horn over in one arc and brings it down on the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "noxaris",
    "name": "Noxaris",
    "element": "darkus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 410,
    "brawlG": 510,
    "description": "A centaur knight of the eclipse in violet and black armour banded with silver. A ring of dark spikes stands behind its horned helmet like a black sun, a magenta stone burns in its chest, and it carries a crescent-bladed staff in one hand and a round shield ringed with magenta on the other arm.",
    "abilities": [
      {
        "id": "eclipse-halo",
        "name": "Eclipse Halo",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "The spiked ring behind its helmet darkens like the moon passing over the sun: adds 200 G to Noxaris.",
        "estimated": true
      },
      {
        "id": "umbral-ward",
        "name": "Umbral Ward",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Noxaris raises its round shield and the magenta ring on it flares: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "moonless-gaze",
        "name": "Moonless Gaze",
        "type": "weaken",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "Its visor glows and the opponent's strength fades into the dark: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "night-siphon",
        "name": "Night Siphon",
        "type": "drain",
        "amount": 200,
        "effect": "shadowOrb",
        "description": "The stone in its chest pulls the light out of the opponent: transfers 200 G from the opponent to Noxaris.",
        "estimated": true
      },
      {
        "id": "crescent-reap",
        "name": "Crescent Reap",
        "type": "attack",
        "amount": 250,
        "effect": "shadowOrb",
        "description": "Noxaris sweeps the crescent blade of its staff round in one long arc through the opponent.",
        "estimated": true
      },
      {
        "id": "dusk-charge",
        "name": "Dusk Charge",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "It lowers its horned helmet and charges on its four armoured legs, trampling the opponent.",
        "estimated": true
      },
      {
        "id": "total-eclipse",
        "name": "Total Eclipse",
        "type": "weaken",
        "amount": 200,
        "effect": "chaosBeam",
        "description": "Its halo swallows every light in the arena, and the opponent's with it: subtracts 200 G from the opponent.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Noxaris",
        "series": "Original",
        "gPower": 410
      },
      {
        "name": "Nightfall Noxaris",
        "series": "Original",
        "gPower": 650,
        "abilities": [
          {
            "id": "dusk-wings",
            "name": "Dusk Wings",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "Its violet wings open wide and the cyan gems at their roots blaze: adds 250 G to Nightfall Noxaris.",
            "estimated": true
          },
          {
            "id": "starless-aegis",
            "name": "Starless Aegis",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Nightfall Noxaris folds its wings round in front of its ringed shield: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "twin-halo-turn",
            "name": "Twin Halo Turn",
            "type": "weaken",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "The spiked halo and the gear ring behind it turn against each other and the opponent's strength drains away: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "night-tide",
            "name": "Night Tide",
            "type": "drain",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "The magenta stones on its chest pull the light out of the opponent: transfers 200 G from the opponent to Nightfall Noxaris.",
            "estimated": true
          },
          {
            "id": "jagged-crescent",
            "name": "Jagged Crescent",
            "type": "attack",
            "amount": 300,
            "effect": "shadowOrb",
            "description": "It swings the jagged silver crescent of its staff down on the opponent in one stroke.",
            "estimated": true
          },
          {
            "id": "wingbeat-gale",
            "name": "Wingbeat Gale",
            "type": "attack",
            "amount": 200,
            "effect": "tornado",
            "description": "One beat of its great wings drives a storm of black feathers through the opponent.",
            "estimated": true
          },
          {
            "id": "nightfall",
            "name": "Nightfall",
            "type": "weaken",
            "amount": 250,
            "effect": "chaosBeam",
            "description": "Its wings close over the arena like the night itself; when they open again, the opponent has 250 G less.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "kilnar",
    "name": "Kilnar",
    "element": "pyrus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 400,
    "brawlG": 500,
    "description": "A great ape that is its own forge. A furnace burns behind the barred door in its beaten copper breastplate and two iron flues blaze on its back. It leans its weight on iron gauntlets as heavy as anvils, its hair is crimson with an ash-grey back, and a smith's leather apron hangs from its belt.",
    "abilities": [
      {
        "id": "bellows-roar",
        "name": "Bellows Roar",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "Kilnar draws a breath deep enough to feed a forge and both flues on its back blaze up: adds 200 G to Kilnar.",
        "estimated": true
      },
      {
        "id": "firedoor-shut",
        "name": "Firedoor Shut",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It crosses its iron gauntlets over the furnace door in its chest: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "soot-choke",
        "name": "Soot Choke",
        "type": "weaken",
        "amount": 150,
        "effect": "flameWave",
        "description": "Black smoke pours from its flues and settles hot on the field: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "heat-tithe",
        "name": "Heat Tithe",
        "type": "drain",
        "amount": 150,
        "effect": "fireball",
        "description": "Its furnace pulls the warmth out of everything near it: transfers 150 G from the opponent to Kilnar.",
        "estimated": true
      },
      {
        "id": "smiths-hook",
        "name": "Smith's Hook",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "One swing of an iron gauntlet, riveted knuckles first.",
        "estimated": true
      },
      {
        "id": "furnace-breath",
        "name": "Furnace Breath",
        "type": "attack",
        "amount": 150,
        "effect": "fireball",
        "description": "It breathes out the fire it carries inside, white at the heart.",
        "estimated": true
      },
      {
        "id": "hammerfall",
        "name": "Hammerfall",
        "type": "attack",
        "amount": 250,
        "effect": "quake",
        "description": "Kilnar rears up and brings both gauntlets down together, as a hammer falls on the anvil.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Kilnar",
        "series": "Original",
        "gPower": 400
      },
      {
        "name": "Crucible Kilnar",
        "series": "Original",
        "gPower": 630,
        "abilities": [
          {
            "id": "crown-of-embers",
            "name": "Crown of Embers",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "The coals in its crown and in both shoulder braziers flare white: adds 250 G to Crucible Kilnar.",
            "estimated": true
          },
          {
            "id": "sealed-crucible",
            "name": "Sealed Crucible",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Crucible Kilnar crosses its gauntlets over the molten metal in its breast: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "slag-shackles",
            "name": "Slag Shackles",
            "type": "weaken",
            "amount": 200,
            "effect": "flameWave",
            "description": "It flings glowing slag that hardens round the opponent's limbs: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "melting-pot",
            "name": "Melting Pot",
            "type": "drain",
            "amount": 200,
            "effect": "fireball",
            "description": "The crucible in its breast melts the opponent's strength down and drinks it in: transfers 200 G from the opponent to Crucible Kilnar.",
            "estimated": true
          },
          {
            "id": "anvil-sentence",
            "name": "Anvil Sentence",
            "type": "attack",
            "amount": 300,
            "effect": "quake",
            "description": "It swings the anvil at the end of its hammer in one great arc and brings it down on the opponent.",
            "estimated": true
          },
          {
            "id": "four-flues-blast",
            "name": "Four Flues Blast",
            "type": "attack",
            "amount": 200,
            "effect": "fireball",
            "description": "All four flues on its back roar at once and the blast leaves its jaws as one ball of white fire.",
            "estimated": true
          },
          {
            "id": "last-casting",
            "name": "The Last Casting",
            "type": "attack",
            "amount": 250,
            "effect": "chaosBeam",
            "description": "It tips the crucible in its breast and pours the whole melt over the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "thalgrim",
    "name": "Thalgrim",
    "element": "aquos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 370,
    "brawlG": 470,
    "description": "The captain from the bottom of the sea: a giant octopus the colour of deep water, blue rings alight on its skin. It took its helmet, its collar and its anchor from the ships that sank to it. One arm is wound round the anchor, one holds a ship's wheel for a shield and six more carry it, so it can strike and guard at the same time.",
    "abilities": [
      {
        "id": "rings-alight",
        "name": "Rings Alight",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "Every ring on its skin blazes blue, as they do before it strikes: adds 200 G to Thalgrim.",
        "estimated": true
      },
      {
        "id": "helm-hard-over",
        "name": "Helm Hard Over",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It swings the ship's wheel into the way and turns the blow aside: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "black-ink",
        "name": "Black Ink",
        "type": "weaken",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "A cloud of ink rolls over the field, too thick to see or breathe in: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "thousand-suckers",
        "name": "A Thousand Suckers",
        "type": "drain",
        "amount": 150,
        "effect": "waterSphere",
        "description": "Its arms close round the opponent and every sucker drinks: transfers 150 G from the opponent to Thalgrim.",
        "estimated": true
      },
      {
        "id": "anchor-haul",
        "name": "Anchor Haul",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "It hauls the anchor off the sea bed and swings it, crown first.",
        "estimated": true
      },
      {
        "id": "siphon-jet",
        "name": "Siphon Jet",
        "type": "attack",
        "amount": 150,
        "effect": "waterJet",
        "description": "Water shot from its funnel at the pressure of the deep.",
        "estimated": true
      },
      {
        "id": "all-hands-down",
        "name": "All Hands Down",
        "type": "attack",
        "amount": 250,
        "effect": "waterSphere",
        "description": "Six arms lift Thalgrim up and all eight come down together.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Thalgrim",
        "series": "Original",
        "gPower": 370
      },
      {
        "name": "Maelstrom Thalgrim",
        "series": "Original",
        "gPower": 540,
        "abilities": [
          {
            "id": "sea-fire",
            "name": "Sea Fire",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "Cold fire runs up the masts and every window of the wreck lights: adds 250 G to Maelstrom Thalgrim.",
            "estimated": true
          },
          {
            "id": "oaken-walls",
            "name": "Oaken Walls",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "It draws in under the hull and lets the old ship take the blow: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "fog-of-the-drowned",
            "name": "Fog of the Drowned",
            "type": "weaken",
            "amount": 200,
            "effect": "waterSphere",
            "description": "Grey fog pours out of the gun ports and nothing in it can find its way: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "spoils-of-the-wreck",
            "name": "Spoils of the Wreck",
            "type": "drain",
            "amount": 200,
            "effect": "waterJet",
            "description": "What sinks belongs to Thalgrim: transfers 200 G from the opponent to Maelstrom Thalgrim.",
            "estimated": true
          },
          {
            "id": "two-great-guns",
            "name": "Two Great Guns",
            "type": "attack",
            "amount": 300,
            "effect": "quake",
            "description": "It swings both bronze cannons round and brings them down like clubs, then fires them.",
            "estimated": true
          },
          {
            "id": "broadside-of-the-deep",
            "name": "Broadside of the Deep",
            "type": "attack",
            "amount": 200,
            "effect": "waterSphere",
            "description": "All six guns of the wreck go off together, loaded with the sea itself.",
            "estimated": true
          },
          {
            "id": "down-with-the-ship",
            "name": "Down with the Ship",
            "type": "drain",
            "amount": 150,
            "effect": "chaosBeam",
            "description": "The arena floor turns to a whirlpool with the wreck at its heart; when the wreck rises again, it brings 150 G of the opponent's up with it.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "gurzhan",
    "name": "Gurzhan",
    "element": "subterra",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 430,
    "brawlG": 530,
    "description": "A war mammoth of the high steppe, a hill of umber hair on four pillars. It carries a hand-knotted carpet on its back and a pair of copper war drums on its shoulders, and the ground answers when they are struck. One tusk broke in its first battle; the stump was capped with gold, and it has not lost since.",
    "abilities": [
      {
        "id": "war-drums",
        "name": "War Drums",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "The copper drums beat on its shoulders and it walks in time to them: adds 150 G to Gurzhan.",
        "estimated": true
      },
      {
        "id": "nine-knots",
        "name": "Nine Knots",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "The carpet's nine guarding knots draw tight and hold against the blow: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "dust-of-the-herd",
        "name": "Dust of the Herd",
        "type": "weaken",
        "amount": 150,
        "effect": "tornado",
        "description": "It stamps up the dust of a thousand mammoths, and the opponent fights blind: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "long-thirst",
        "name": "The Long Thirst",
        "type": "drain",
        "amount": 100,
        "effect": "quake",
        "description": "Its trunk finds the opponent's strength as it finds water under dry ground: transfers 100 G from the opponent to Gurzhan.",
        "estimated": true
      },
      {
        "id": "one-tusk-charge",
        "name": "One-Tusk Charge",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "It lowers its head and runs, the whole tusk first and the hill behind it.",
        "estimated": true
      },
      {
        "id": "trunk-throw",
        "name": "Trunk Throw",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "It pulls a boulder out of the ground with its trunk and throws it.",
        "estimated": true
      },
      {
        "id": "hill-comes-down",
        "name": "The Hill Comes Down",
        "type": "attack",
        "amount": 250,
        "effect": "quake",
        "description": "It rears up on its hind legs and comes down with all of its weight.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Gurzhan",
        "series": "Original",
        "gPower": 430
      },
      {
        "name": "Warlord Gurzhan",
        "series": "Original",
        "gPower": 660,
        "abilities": [
          {
            "id": "nine-banners",
            "name": "Nine Banners",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "Nine banners rise out of the dust behind it, and every one is its own: adds 250 G to Warlord Gurzhan.",
            "estimated": true
          },
          {
            "id": "eight-pointed-star",
            "name": "Eight-Pointed Star",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "It plants its feet and takes the blow on the star of its round shield: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "dust-over-the-sun",
            "name": "Dust over the Sun",
            "type": "weaken",
            "amount": 200,
            "effect": "tornado",
            "description": "It sweeps its carpet cloak round and the dust of the steppe puts out the sun: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "tribute-of-the-steppe",
            "name": "Tribute of the Steppe",
            "type": "drain",
            "amount": 150,
            "effect": "quake",
            "description": "Whoever stands on its ground pays for it: transfers 150 G from the opponent to Warlord Gurzhan.",
            "estimated": true
          },
          {
            "id": "the-gurz-falls",
            "name": "The Gurz Falls",
            "type": "attack",
            "amount": 350,
            "effect": "quake",
            "description": "One blow of the gurz, its flanged mace, straight down.",
            "estimated": true
          },
          {
            "id": "golden-tusk",
            "name": "Golden Tusk",
            "type": "attack",
            "amount": 200,
            "effect": "quake",
            "description": "It strikes with the tusk that broke once, cast again in gold.",
            "estimated": true
          },
          {
            "id": "the-whole-host",
            "name": "The Whole Host",
            "type": "attack",
            "amount": 250,
            "effect": "chaosBeam",
            "description": "It lifts its trunk and sounds the charge; the host it once led comes out of the ground and rides over the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "yelvorn",
    "name": "Yelvorn",
    "element": "ventus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 350,
    "brawlG": 450,
    "description": "A tall silver stag the wind never leaves alone. Its antlers are two living junipers, bent back by the gale and hung with small bronze bells, and it wears fallen leaves over its shoulders like a rider's cloak. You hear the bells first; by the time you see Yelvorn, it is already behind you.",
    "abilities": [
      {
        "id": "wind-gets-up",
        "name": "The Wind Gets Up",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "The gale that bent its antlers rises behind it, and every bell rings at once: adds 200 G to Yelvorn.",
        "estimated": true
      },
      {
        "id": "ring-of-jade",
        "name": "Ring of Jade",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "The jade on its chest hums and the blow goes round it like air: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "bells-in-the-mist",
        "name": "Bells in the Mist",
        "type": "weaken",
        "amount": 100,
        "effect": "tornado",
        "description": "The bells sound from every side, and the opponent turns the wrong way: subtracts 100 G from the opponent.",
        "estimated": true
      },
      {
        "id": "leaf-by-leaf",
        "name": "Leaf by Leaf",
        "type": "drain",
        "amount": 150,
        "effect": "tornado",
        "description": "Its leaves settle on the opponent, and each one flies home heavier: transfers 150 G from the opponent to Yelvorn.",
        "estimated": true
      },
      {
        "id": "juniper-crown",
        "name": "Juniper Crown",
        "type": "attack",
        "amount": 200,
        "effect": "tornado",
        "description": "It lowers its antlers and runs with the wind at its back.",
        "estimated": true
      },
      {
        "id": "red-hooves",
        "name": "Red Hooves",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "It rears up and strikes with both red-wound forelegs.",
        "estimated": true
      },
      {
        "id": "autumn-in-one-breath",
        "name": "Autumn in One Breath",
        "type": "attack",
        "amount": 250,
        "effect": "tornado",
        "description": "Every leaf of its cloak leaves at the same moment, edge first.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Yelvorn",
        "series": "Original",
        "gPower": 350
      },
      {
        "name": "Monsoon Yelvorn",
        "series": "Original",
        "gPower": 530,
        "abilities": [
          {
            "id": "the-rains-come",
            "name": "The Rains Come",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "It climbs, the clouds close round it, and the first drops fall upwards: adds 250 G to Monsoon Yelvorn.",
            "estimated": true
          },
          {
            "id": "temple-bell",
            "name": "Temple Bell",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "One stroke of the great bell on its neck, and nothing else is heard: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "low-pressure",
            "name": "Low Pressure",
            "type": "weaken",
            "amount": 200,
            "effect": "tornado",
            "description": "The air grows thin and heavy at once, and the opponent sinks to its knees: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "drink-the-river",
            "name": "Drink the River",
            "type": "drain",
            "amount": 150,
            "effect": "waterSphere",
            "description": "It draws the water up out of the ground, and the opponent's strength with it: transfers 150 G from the opponent to Monsoon Yelvorn.",
            "estimated": true
          },
          {
            "id": "nine-coils",
            "name": "Nine Coils",
            "type": "attack",
            "amount": 300,
            "effect": "tornado",
            "description": "It winds round the opponent faster than the eye and pulls tight.",
            "estimated": true
          },
          {
            "id": "orchard-storm",
            "name": "Orchard Storm",
            "type": "attack",
            "amount": 250,
            "effect": "tornado",
            "description": "Its trees shed all their blossom, and the petals cut like hail.",
            "estimated": true
          },
          {
            "id": "sky-falls-down",
            "name": "The Sky Falls Down",
            "type": "weaken",
            "amount": 250,
            "effect": "chaosBeam",
            "description": "The bell tolls once more and the whole monsoon comes down in one breath: subtracts 250 G from the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "kaolith",
    "name": "Kaolith",
    "element": "haos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 440,
    "brawlG": 540,
    "description": "The guardian of a temple that is no longer there: a lion-dog of white porcelain, broken once and put back together with gold. It never saw a reason to stop guarding. The lamp under its paw is the last light of that temple, and nobody has yet managed to make it lift the paw.",
    "abilities": [
      {
        "id": "mended-with-gold",
        "name": "Mended with Gold",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "Every crack it ever had shines at once: adds 150 G to Kaolith.",
        "estimated": true
      },
      {
        "id": "nobody-passes",
        "name": "Nobody Passes",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It sits down in front of the gate, and that is the end of the matter: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "polite-warning",
        "name": "Polite Warning",
        "type": "weaken",
        "amount": 150,
        "effect": "aura",
        "description": "It shows all of its teeth, slowly, one after another: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "lamp-tax",
        "name": "Lamp Tax",
        "type": "drain",
        "amount": 100,
        "effect": "lightBeam",
        "description": "Whoever stands in the light of its lamp pays for the oil: transfers 100 G from the opponent to Kaolith.",
        "estimated": true
      },
      {
        "id": "paw-off-the-lamp",
        "name": "Paw off the Lamp",
        "type": "attack",
        "amount": 250,
        "effect": "lightBeam",
        "description": "For one moment it lifts its paw, and all the light in the lamp gets out.",
        "estimated": true
      },
      {
        "id": "kiln-bark",
        "name": "Kiln Bark",
        "type": "attack",
        "amount": 200,
        "effect": "lightBeam",
        "description": "It was fired at a thousand degrees and has kept some of them in its throat.",
        "estimated": true
      },
      {
        "id": "stone-step-pounce",
        "name": "Stone Step Pounce",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "A statue weighs what a statue weighs, also when it jumps.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Kaolith",
        "series": "Original",
        "gPower": 440
      },
      {
        "name": "Seraph Kaolith",
        "series": "Original",
        "gPower": 670,
        "abilities": [
          {
            "id": "morning-in-the-windows",
            "name": "Morning in the Windows",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "The sun comes up behind its wings, and every pane catches it: adds 250 G to Seraph Kaolith.",
            "estimated": true
          },
          {
            "id": "rose-window",
            "name": "Rose Window",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "The window on its breast opens and swallows the blow whole: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "blinding-colours",
            "name": "Blinding Colours",
            "type": "weaken",
            "amount": 200,
            "effect": "aura",
            "description": "Blue, amber and red fall on the opponent all together, and it can no longer tell where to look: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "light-through-you",
            "name": "Light Through You",
            "type": "drain",
            "amount": 150,
            "effect": "lightBeam",
            "description": "It holds the opponent up against the light like a pane of glass: transfers 150 G from the opponent to Seraph Kaolith.",
            "estimated": true
          },
          {
            "id": "lamp-on-the-tail",
            "name": "Lamp on the Tail",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "It turns its back, which is a mistake to be glad about: the lamp comes round on the end of the tail.",
            "estimated": true
          },
          {
            "id": "thousand-panes",
            "name": "A Thousand Panes",
            "type": "attack",
            "amount": 300,
            "effect": "lightBeam",
            "description": "The wings come down, and each feather throws a beam of its own colour.",
            "estimated": true
          },
          {
            "id": "temple-stands-again",
            "name": "The Temple Stands Again",
            "type": "attack",
            "amount": 250,
            "effect": "chaosBeam",
            "description": "For the length of one breath the whole temple is there again, built of light, and there is no room in it for the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "vesperoth",
    "name": "Vesperoth",
    "element": "darkus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 330,
    "brawlG": 430,
    "description": "A great bat that slept in an amethyst cave until the crystals grew into its back. It walks on its knuckles with its wings pulled round it like a cloak, plum leather outside and the whole night sky inside. It is not the strongest, but it has heard your next move before you have thought of it.",
    "abilities": [
      {
        "id": "ears-like-that",
        "name": "Ears Like That",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "It turns one ear, and knows where your heart is and how fast it beats: adds 150 G to Vesperoth.",
        "estimated": true
      },
      {
        "id": "cloak-of-evening",
        "name": "Cloak of Evening",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It pulls the sky round itself and is simply not there: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "too-high-to-hear",
        "name": "Too High to Hear",
        "type": "weaken",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "A note nobody can hear, except in the knees: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "counting-your-stars",
        "name": "Counting Your Stars",
        "type": "drain",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "One by one the stars on its wings go on, and one by one the opponent's strength goes out: transfers 150 G from the opponent to Vesperoth.",
        "estimated": true
      },
      {
        "id": "hang-time",
        "name": "Hang Time",
        "type": "attack",
        "amount": 200,
        "effect": "shadowOrb",
        "description": "It lets go of the ceiling exactly above you.",
        "estimated": true
      },
      {
        "id": "amethyst-back",
        "name": "Amethyst Back",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "It rolls over in its sleep, with the whole cave still on its back.",
        "estimated": true
      },
      {
        "id": "knuckle-walk",
        "name": "Knuckle Walk",
        "type": "attack",
        "amount": 250,
        "effect": "quake",
        "description": "Two steps on the knuckles, each a little louder than the last, and then no more steps.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Vesperoth",
        "series": "Original",
        "gPower": 330
      },
      {
        "name": "Requiem Vesperoth",
        "series": "Original",
        "gPower": 520,
        "abilities": [
          {
            "id": "all-the-stops-out",
            "name": "All the Stops Out",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "All eleven pipes draw breath together: adds 250 G to Requiem Vesperoth.",
            "estimated": true
          },
          {
            "id": "rest-in-the-music",
            "name": "A Rest in the Music",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "It lifts one wing, and for a whole bar nothing is allowed to happen: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "wrong-key",
            "name": "Wrong Key",
            "type": "weaken",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "It plays the opponent's own footsteps back to it, half a tone too low: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "new-moon-old-moon",
            "name": "New Moon, Old Moon",
            "type": "drain",
            "amount": 150,
            "effect": "shadowOrb",
            "description": "What wanes on one wing waxes on the other: transfers 150 G from the opponent to Requiem Vesperoth.",
            "estimated": true
          },
          {
            "id": "low-c",
            "name": "Low C",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "The longest pipe has only one note, and the ground does not like it.",
            "estimated": true
          },
          {
            "id": "eleven-pipes",
            "name": "Eleven Pipes",
            "type": "attack",
            "amount": 300,
            "effect": "shadowOrb",
            "description": "A chord with a violet light in the mouth of every pipe, all of them turned one way.",
            "estimated": true
          },
          {
            "id": "last-page",
            "name": "The Last Page",
            "type": "weaken",
            "amount": 250,
            "effect": "chaosBeam",
            "description": "It turns the page, there is nothing written on it, and then it plays that: subtracts 250 G from the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "fanarix",
    "name": "Fanarix",
    "element": "pyrus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 350,
    "brawlG": 450,
    "description": "A fox out of the lantern festival that went home with nobody. Paper lanterns ride on its tails, every one lit from its own small fire, and it carries the last of the evening from town to town. It is light, quick and never where the smoke is.",
    "abilities": [
      {
        "id": "hold-the-light",
        "name": "Hold the Light",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "It turns every wick up at once: adds 150 G to Fanarix.",
        "estimated": true
      },
      {
        "id": "paper-wall",
        "name": "Paper Wall",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Forty lanterns swing in between: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "smoke-in-your-eyes",
        "name": "Smoke in Your Eyes",
        "type": "weaken",
        "amount": 150,
        "effect": "flameWave",
        "description": "It snuffs one tail and lets you walk through what is left of it: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "moth-to-it",
        "name": "Moth to It",
        "type": "weaken",
        "amount": 150,
        "effect": "fireball",
        "description": "You did not mean to come closer. You came closer: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "string-of-lanterns",
        "name": "String of Lanterns",
        "type": "attack",
        "amount": 200,
        "effect": "flameWave",
        "description": "They go off one after another, all the way down the street.",
        "estimated": true
      },
      {
        "id": "last-dance-of-the-evening",
        "name": "Last Dance of the Evening",
        "type": "attack",
        "amount": 200,
        "effect": "fireball",
        "description": "Round once, round twice, and a tail in your face.",
        "estimated": true
      },
      {
        "id": "up-it-goes",
        "name": "Up It Goes",
        "type": "attack",
        "amount": 150,
        "effect": "fireball",
        "description": "One lantern, let go of at just the right moment.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Fanarix",
        "series": "Original",
        "gPower": 350
      },
      {
        "name": "Vigil Fanarix",
        "series": "Original",
        "gPower": 540,
        "abilities": [
          {
            "id": "lanterns-on-the-pole",
            "name": "Lanterns on the Pole",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "One fire for every house that is still awake: adds 250 G to Vigil Fanarix.",
            "estimated": true
          },
          {
            "id": "nobody-goes-out-tonight",
            "name": "Nobody Goes Out Tonight",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "It holds the pole across the road: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "nine-lights-in-the-fog",
            "name": "Nine Lights in the Fog",
            "type": "weaken",
            "amount": 200,
            "effect": "flameWave",
            "description": "Only one of them is the fox, and you have just walked past it: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "oil-from-your-lamp",
            "name": "Oil from Your Lamp",
            "type": "drain",
            "amount": 150,
            "effect": "flameWave",
            "description": "Yours goes down, its own burns up: transfers 150 G from the opponent to Vigil Fanarix.",
            "estimated": true
          },
          {
            "id": "the-watch-goes-round",
            "name": "The Watch Goes Round",
            "type": "attack",
            "amount": 250,
            "effect": "flameWave",
            "description": "Down one street and up the next, and it ends where you are standing.",
            "estimated": true
          },
          {
            "id": "every-wick-at-once",
            "name": "Every Wick at Once",
            "type": "attack",
            "amount": 300,
            "effect": "fireball",
            "description": "For a moment it is noon, and very warm.",
            "estimated": true
          },
          {
            "id": "knock-with-the-pole",
            "name": "Knock with the Pole",
            "type": "attack",
            "amount": 200,
            "effect": "quake",
            "description": "Twice on the stones, and the third time not on the stones.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "vitrok",
    "name": "Vitrok",
    "element": "pyrus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 420,
    "brawlG": 520,
    "description": "A scorpion blown on a glassmaker's pipe and never put out to cool. The colours still move in its shell, its sting hangs like a drop that has not made up its mind to fall. People say glass is easily broken. Nobody says it twice.",
    "abilities": [
      {
        "id": "back-in-the-furnace",
        "name": "Back in the Furnace",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "It glows from the inside again: adds 150 G to Vitrok.",
        "estimated": true
      },
      {
        "id": "a-drop-at-the-end",
        "name": "A Drop at the End",
        "type": "attack",
        "amount": 250,
        "effect": "fireball",
        "description": "It hangs, it stretches, it lets go.",
        "estimated": true
      },
      {
        "id": "thousand-flowers",
        "name": "Thousand Flowers",
        "type": "weaken",
        "amount": 150,
        "effect": "flameWave",
        "description": "Every little pattern in its shell looks at you at once: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "still-soft-inside",
        "name": "Still Soft Inside",
        "type": "drain",
        "amount": 150,
        "effect": "flameWave",
        "description": "It drinks the heat out of the blow you just gave it: transfers 150 G from the opponent to Vitrok.",
        "estimated": true
      },
      {
        "id": "sharp-when-broken",
        "name": "Sharp When Broken",
        "type": "attack",
        "amount": 200,
        "effect": "flameWave",
        "description": "Go on. Break it.",
        "estimated": true
      },
      {
        "id": "two-tongs",
        "name": "Two Tongs",
        "type": "attack",
        "amount": 150,
        "effect": "fireball",
        "description": "This is how one holds a thing one is not finished with.",
        "estimated": true
      },
      {
        "id": "annealed",
        "name": "Annealed",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Slowly, slowly, and then nothing will crack it: cancels the opponent's last ability card.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Vitrok",
        "series": "Original",
        "gPower": 420
      },
      {
        "name": "Molten Vitrok",
        "series": "Original",
        "gPower": 640,
        "abilities": [
          {
            "id": "white-heat",
            "name": "White Heat",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "You cannot look at it any more, and it can look at you: adds 250 G to Molten Vitrok.",
            "estimated": true
          },
          {
            "id": "it-runs-together-again",
            "name": "It Runs Together Again",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "The crack closes before you have heard it: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "pour",
            "name": "Pour",
            "type": "attack",
            "amount": 300,
            "effect": "flameWave",
            "description": "Everything that was in the pot, and it was a big pot.",
            "estimated": true
          },
          {
            "id": "skin-on-the-glass",
            "name": "Skin on the Glass",
            "type": "weaken",
            "amount": 200,
            "effect": "flameWave",
            "description": "Your blow goes in, and the glass sets round it: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "the-last-gather",
            "name": "The Last Gather",
            "type": "attack",
            "amount": 250,
            "effect": "fireball",
            "description": "One more turn on the pipe, and it swings.",
            "estimated": true
          },
          {
            "id": "cullet",
            "name": "Cullet",
            "type": "drain",
            "amount": 100,
            "effect": "flameWave",
            "description": "Broken things go back into the furnace, yours too: transfers 100 G from the opponent to Molten Vitrok.",
            "estimated": true
          },
          {
            "id": "too-hot-to-hold",
            "name": "Too Hot to Hold",
            "type": "attack",
            "amount": 200,
            "effect": "fireball",
            "description": "So it hands it to you.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "nilugor",
    "name": "Nilugor",
    "element": "aquos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 430,
    "brawlG": 530,
    "description": "The old toad of the lotus pond. Leaves have grown over its back, a flower opens there every morning, and it has sat so long in one place that the water goes round it politely. It fights the way it does everything: once, and with its whole weight.",
    "abilities": [
      {
        "id": "full-breath",
        "name": "Full Breath",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "It fills up slowly, and goes on filling up: adds 200 G to Nilugor.",
        "estimated": true
      },
      {
        "id": "sit-on-it",
        "name": "Sit on It",
        "type": "attack",
        "amount": 250,
        "effect": "waterSphere",
        "description": "No hurry at all, and no way out from under.",
        "estimated": true
      },
      {
        "id": "lily-pad",
        "name": "Lily Pad",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "The blow lands on a leaf and floats off: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "pond-in-the-rain",
        "name": "Pond in the Rain",
        "type": "weaken",
        "amount": 150,
        "effect": "waterJet",
        "description": "Every drop makes a ring, and every ring takes a little: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "quicker-than-it-looks",
        "name": "Quicker Than It Looks",
        "type": "attack",
        "amount": 150,
        "effect": "waterJet",
        "description": "The tongue was out and back before you saw it move.",
        "estimated": true
      },
      {
        "id": "morning-lotus",
        "name": "Morning Lotus",
        "type": "drain",
        "amount": 100,
        "effect": "waterSphere",
        "description": "The flower on its back opens and drinks: transfers 100 G from the opponent to Nilugor.",
        "estimated": true
      },
      {
        "id": "everybody-out-of-the-water",
        "name": "Everybody Out of the Water",
        "type": "attack",
        "amount": 200,
        "effect": "waterSphere",
        "description": "It jumps in. The pond jumps out.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Nilugor",
        "series": "Original",
        "gPower": 430
      },
      {
        "name": "Stormdrum Nilugor",
        "series": "Original",
        "gPower": 650,
        "abilities": [
          {
            "id": "seven-drums",
            "name": "Seven Drums",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "They start one after another, and then you cannot tell them apart: adds 250 G to Stormdrum Nilugor.",
            "estimated": true
          },
          {
            "id": "count-until-the-thunder",
            "name": "Count until the Thunder",
            "type": "weaken",
            "amount": 200,
            "effect": "waterJet",
            "description": "One. Tw—: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "rain-on-skins",
            "name": "Rain on Skins",
            "type": "weaken",
            "amount": 150,
            "effect": "waterJet",
            "description": "Such a soft sound. It goes on all night: subtracts 150 G from the opponent.",
            "estimated": true
          },
          {
            "id": "cloudburst",
            "name": "Cloudburst",
            "type": "attack",
            "amount": 300,
            "effect": "waterSphere",
            "description": "The whole pond, from above.",
            "estimated": true
          },
          {
            "id": "hand-flat-on-the-drum",
            "name": "Hand Flat on the Drum",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "And there is not a sound: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "the-big-one",
            "name": "The Big One",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "You do not hear that drum. You sit down.",
            "estimated": true
          },
          {
            "id": "it-jumps-to-the-beat",
            "name": "It Jumps to the Beat",
            "type": "attack",
            "amount": 200,
            "effect": "quake",
            "description": "It is heavier than it was, and it still likes to jump.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "velmeris",
    "name": "Velmeris",
    "element": "aquos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 360,
    "brawlG": 460,
    "description": "When the ballroom went down with the ship the chandelier kept burning. Something soft and very old moved in under it, put on the mask that was lying there and learned to dance. It bows before it strikes, and it expects you to bow as well.",
    "abilities": [
      {
        "id": "may-i-have-this-dance",
        "name": "May I Have This Dance",
        "type": "drain",
        "amount": 150,
        "effect": "waterSphere",
        "description": "It leads, and you find you are giving it everything: transfers 150 G from the opponent to Velmeris.",
        "estimated": true
      },
      {
        "id": "all-candles-lit",
        "name": "All Candles Lit",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "The lights come up again at the bottom of the sea: adds 150 G to Velmeris.",
        "estimated": true
      },
      {
        "id": "behind-the-mask",
        "name": "Behind the Mask",
        "type": "weaken",
        "amount": 200,
        "effect": "waterSphere",
        "description": "It lifts it. Only a little: subtracts 200 G from the opponent.",
        "estimated": true
      },
      {
        "id": "curtsy",
        "name": "Curtsy",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It goes down so gracefully that the blow passes over: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "train-of-the-gown",
        "name": "Train of the Gown",
        "type": "attack",
        "amount": 150,
        "effect": "waterJet",
        "description": "It is four times as long as you thought, and it stings.",
        "estimated": true
      },
      {
        "id": "the-chandelier-comes-down",
        "name": "The Chandelier Comes Down",
        "type": "attack",
        "amount": 250,
        "effect": "waterSphere",
        "description": "The whole of it, lights and all.",
        "estimated": true
      },
      {
        "id": "string-of-pearls",
        "name": "String of Pearls",
        "type": "attack",
        "amount": 150,
        "effect": "waterJet",
        "description": "Counted out one by one, rather hard.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Velmeris",
        "series": "Original",
        "gPower": 360
      },
      {
        "name": "Masquerade Velmeris",
        "series": "Original",
        "gPower": 560,
        "abilities": [
          {
            "id": "guess-who",
            "name": "Guess Who",
            "type": "weaken",
            "amount": 250,
            "effect": "waterSphere",
            "description": "Two masks, one mirror and no face at all: subtracts 250 G from the opponent.",
            "estimated": true
          },
          {
            "id": "the-ball-begins",
            "name": "The Ball Begins",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "The doors open, and the music is already playing: adds 200 G to Masquerade Velmeris.",
            "estimated": true
          },
          {
            "id": "the-other-mask",
            "name": "The Other Mask",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "You have struck the one that laughs. It was the other one: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "midnight-masks-off",
            "name": "Midnight, Masks Off",
            "type": "attack",
            "amount": 300,
            "effect": "waterSphere",
            "description": "Everybody takes theirs off. So does it.",
            "estimated": true
          },
          {
            "id": "change-of-partners",
            "name": "Change of Partners",
            "type": "drain",
            "amount": 200,
            "effect": "waterSphere",
            "description": "Somehow you are holding nothing, and it has both hands full: transfers 200 G from the opponent to Masquerade Velmeris.",
            "estimated": true
          },
          {
            "id": "silk-and-salt",
            "name": "Silk and Salt",
            "type": "attack",
            "amount": 200,
            "effect": "waterJet",
            "description": "The sleeve only brushes your cheek.",
            "estimated": true
          },
          {
            "id": "last-waltz",
            "name": "Last Waltz",
            "type": "attack",
            "amount": 250,
            "effect": "waterSphere",
            "description": "Three steps. You get through the first.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "pangrell",
    "name": "Pangrell",
    "element": "subterra",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 440,
    "brawlG": 540,
    "description": "When the hill slid, the pangolin curled round the houses, and when it was over it got up again with the whole town on its back. The lamps are still lit up there. It walks carefully, carries the key of the gate in its claws, and will not be hurried by anyone.",
    "abilities": [
      {
        "id": "curl-round-them",
        "name": "Curl Round Them",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Tiles out, town in: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "ring-the-bell",
        "name": "Ring the Bell",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "The bell in the tower goes, and everyone up there holds on: adds 200 G to Pangrell.",
        "estimated": true
      },
      {
        "id": "downhill",
        "name": "Downhill",
        "type": "attack",
        "amount": 250,
        "effect": "quake",
        "description": "It rolls itself up and lets the slope do the rest.",
        "estimated": true
      },
      {
        "id": "loose-tiles",
        "name": "Loose Tiles",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "Watch your head. And again. And again.",
        "estimated": true
      },
      {
        "id": "gate-shut",
        "name": "Gate Shut",
        "type": "weaken",
        "amount": 150,
        "effect": "quake",
        "description": "Turned twice in the lock: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "sweep-the-street",
        "name": "Sweep the Street",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "One stroke of the tail, kerb to kerb.",
        "estimated": true
      },
      {
        "id": "toll-at-the-bridge",
        "name": "Toll at the Bridge",
        "type": "drain",
        "amount": 100,
        "effect": "quake",
        "description": "Nobody goes over for nothing: transfers 100 G from the opponent to Pangrell.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Pangrell",
        "series": "Original",
        "gPower": 440
      },
      {
        "name": "Citadel Pangrell",
        "series": "Original",
        "gPower": 670,
        "abilities": [
          {
            "id": "man-the-walls",
            "name": "Man the Walls",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "There is a light in every window and somebody at each of them: adds 250 G to Citadel Pangrell.",
            "estimated": true
          },
          {
            "id": "gate-on-its-arm",
            "name": "Gate on Its Arm",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Oak, iron and a lamp on either side: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "the-key-turns",
            "name": "The Key Turns",
            "type": "attack",
            "amount": 300,
            "effect": "quake",
            "description": "It is a very large key, and it does not need a lock.",
            "estimated": true
          },
          {
            "id": "long-siege",
            "name": "Long Siege",
            "type": "weaken",
            "amount": 200,
            "effect": "quake",
            "description": "They have bread up there until spring. What have you got: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "the-town-stands-up",
            "name": "The Town Stands Up",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "Upper town, lower town and market, all at the same time.",
            "estimated": true
          },
          {
            "id": "tithe",
            "name": "Tithe",
            "type": "drain",
            "amount": 100,
            "effect": "quake",
            "description": "One sack in ten, and it counts them itself: transfers 100 G from the opponent to Citadel Pangrell.",
            "estimated": true
          },
          {
            "id": "chimney-smoke",
            "name": "Chimney Smoke",
            "type": "weaken",
            "amount": 150,
            "effect": "aura",
            "description": "They have put green wood on, all of them together: subtracts 150 G from the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "sahrakesh",
    "name": "Sahrakesh",
    "element": "subterra",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 370,
    "brawlG": 470,
    "description": "The caravans knew the palace by its blue tiles, then the sand came and took it. The serpent that slept under the floor came up wearing them. When it spreads its hood you see the old ceiling again, star by star, and by then it is too late to look away.",
    "abilities": [
      {
        "id": "counting-the-tiles",
        "name": "Counting the Tiles",
        "type": "weaken",
        "amount": 200,
        "effect": "quake",
        "description": "You start in one corner and never reach the other: subtracts 200 G from the opponent.",
        "estimated": true
      },
      {
        "id": "under-the-floor",
        "name": "Under the Floor",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Sand, and nothing on it but a line: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "the-whole-ceiling",
        "name": "The Whole Ceiling",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "The hood opens, star by star: adds 150 G to Sahrakesh.",
        "estimated": true
      },
      {
        "id": "noon",
        "name": "Noon",
        "type": "weaken",
        "amount": 150,
        "effect": "aura",
        "description": "No shadow anywhere, and no water: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "turn-upon-turn",
        "name": "Turn upon Turn",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "Once round is a warning. It goes round four times.",
        "estimated": true
      },
      {
        "id": "dune-walks-at-night",
        "name": "Dune Walks at Night",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "You camped beside it. It has moved.",
        "estimated": true
      },
      {
        "id": "straight-as-a-thread",
        "name": "Straight as a Thread",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "All that coil, for one short line.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Sahrakesh",
        "series": "Original",
        "gPower": 370
      },
      {
        "name": "Mirage Sahrakesh",
        "series": "Original",
        "gPower": 570,
        "abilities": [
          {
            "id": "seven-leaves-of-the-fan",
            "name": "Seven Leaves of the Fan",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "They open one behind the other, and the last is the widest: adds 200 G to Mirage Sahrakesh.",
            "estimated": true
          },
          {
            "id": "water-over-there",
            "name": "Water over There",
            "type": "weaken",
            "amount": 250,
            "effect": "aura",
            "description": "Trees too, and a well. It is only a little further: subtracts 250 G from the opponent.",
            "estimated": true
          },
          {
            "id": "the-carpet-lifts",
            "name": "The Carpet Lifts",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Just a hand's breadth, and just in time: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "rub-the-lamp",
            "name": "Rub the Lamp",
            "type": "drain",
            "amount": 200,
            "effect": "aura",
            "description": "Three wishes. The first one was yours: transfers 200 G from the opponent to Mirage Sahrakesh.",
            "estimated": true
          },
          {
            "id": "wall-of-sand",
            "name": "Wall of Sand",
            "type": "attack",
            "amount": 300,
            "effect": "quake",
            "description": "At first it is only a brown line along the sky.",
            "estimated": true
          },
          {
            "id": "from-under-the-pattern",
            "name": "From Under the Pattern",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "You were following the border with your eyes.",
            "estimated": true
          },
          {
            "id": "shake-the-rug",
            "name": "Shake the Rug",
            "type": "attack",
            "amount": 200,
            "effect": "tornado",
            "description": "You were still standing on it.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "zelmantis",
    "name": "Zelmantis",
    "element": "ventus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 380,
    "brawlG": 480,
    "description": "A wanderer from the bamboo wood with a straw hat over its eyes and a saffron scarf in the wind. It has two blades of old jade that it keeps blunt, because it has never needed the edge, and it would really rather have finished its tea.",
    "abilities": [
      {
        "id": "hat-down",
        "name": "Hat Down",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It tips the brim, and the blow goes by overhead: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "blunt-is-enough",
        "name": "Blunt Is Enough",
        "type": "attack",
        "amount": 250,
        "effect": "tornado",
        "description": "One step, one cut, and it is already walking on.",
        "estimated": true
      },
      {
        "id": "fan-and-fan-again",
        "name": "Fan and Fan Again",
        "type": "weaken",
        "amount": 150,
        "effect": "tornado",
        "description": "The left fan takes your balance, the right one takes your breath: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "leaf-on-the-water",
        "name": "Leaf on the Water",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "It stands quite still, and gets better at it: adds 150 G to Zelmantis.",
        "estimated": true
      },
      {
        "id": "tea-first",
        "name": "Tea First",
        "type": "boost",
        "amount": 100,
        "effect": "aura",
        "description": "You may wait: adds 100 G to Zelmantis.",
        "estimated": true
      },
      {
        "id": "bend-dont-break",
        "name": "Bend, Don't Break",
        "type": "drain",
        "amount": 100,
        "effect": "tornado",
        "description": "The harder the wind, the further it swings back: transfers 100 G from the opponent to Zelmantis.",
        "estimated": true
      },
      {
        "id": "bamboo-rain",
        "name": "Bamboo Rain",
        "type": "attack",
        "amount": 200,
        "effect": "tornado",
        "description": "It cut the grove some time ago. Now it falls.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Zelmantis",
        "series": "Original",
        "gPower": 380
      },
      {
        "name": "Typhoon Zelmantis",
        "series": "Original",
        "gPower": 600,
        "abilities": [
          {
            "id": "two-suns-one-storm",
            "name": "Two Suns, One Storm",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "Both fans open to their whole round: adds 250 G to Typhoon Zelmantis.",
            "estimated": true
          },
          {
            "id": "four-blades-one-breath",
            "name": "Four Blades, One Breath",
            "type": "attack",
            "amount": 300,
            "effect": "tornado",
            "description": "In, and out, and it puts them away.",
            "estimated": true
          },
          {
            "id": "coat-of-straw",
            "name": "Coat of Straw",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "The rain runs off it, and so do you: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "eye-of-the-storm",
            "name": "Eye of the Storm",
            "type": "weaken",
            "amount": 200,
            "effect": "tornado",
            "description": "It is quite calm where you are. Do not take a step: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "the-painted-wave",
            "name": "The Painted Wave",
            "type": "attack",
            "amount": 250,
            "effect": "waterSphere",
            "description": "It folds the fan, and the sea stays where it was.",
            "estimated": true
          },
          {
            "id": "out-of-your-sails",
            "name": "Out of Your Sails",
            "type": "drain",
            "amount": 150,
            "effect": "tornado",
            "description": "One turn of the left fan: transfers 150 G from the opponent to Typhoon Zelmantis.",
            "estimated": true
          },
          {
            "id": "cold-tea",
            "name": "Cold Tea",
            "type": "attack",
            "amount": 200,
            "effect": "tornado",
            "description": "And whose fault is that.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "chamerune",
    "name": "Chamerune",
    "element": "ventus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 390,
    "brawlG": 490,
    "description": "The weather keeper of the drowned temple. It slept on the stair so long that the stones came away with it, each with its wind sign cut in it and lit. One of its eyes watches you, the other watches the clouds, and the clouds do as they are told.",
    "abilities": [
      {
        "id": "the-third-stone",
        "name": "The Third Stone",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "It reads the sign out loud, and the wind answers: adds 150 G to Chamerune.",
        "estimated": true
      },
      {
        "id": "not-that-green",
        "name": "Not That Green",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "You were looking straight at it: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "one-eye-on-you",
        "name": "One Eye on You",
        "type": "weaken",
        "amount": 150,
        "effect": "tornado",
        "description": "The other one is on the way out you were counting on: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "change-in-the-weather",
        "name": "Change in the Weather",
        "type": "drain",
        "amount": 150,
        "effect": "tornado",
        "description": "It was with you a moment ago: transfers 150 G from the opponent to Chamerune.",
        "estimated": true
      },
      {
        "id": "longer-than-itself",
        "name": "Longer Than Itself",
        "type": "attack",
        "amount": 200,
        "effect": "tornado",
        "description": "The tongue. It is a good deal longer than itself.",
        "estimated": true
      },
      {
        "id": "wound-up",
        "name": "Wound Up",
        "type": "attack",
        "amount": 200,
        "effect": "tornado",
        "description": "It has been winding that tail since the rains.",
        "estimated": true
      },
      {
        "id": "stair-of-the-temple",
        "name": "Stair of the Temple",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "All nine steps, one after the other.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Chamerune",
        "series": "Original",
        "gPower": 390
      },
      {
        "name": "Solstice Chamerune",
        "series": "Original",
        "gPower": 590,
        "abilities": [
          {
            "id": "longest-day",
            "name": "Longest Day",
            "type": "boost",
            "amount": 250,
            "effect": "lightBeam",
            "description": "The light comes through all three gates in one line: adds 250 G to Solstice Chamerune.",
            "estimated": true
          },
          {
            "id": "longest-night",
            "name": "Longest Night",
            "type": "weaken",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "Same stones, other side of the year: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "through-the-gate",
            "name": "Through the Gate",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Your blow goes in on this side. Nobody has seen it come out: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "the-sunstone-unrolls",
            "name": "The Sunstone Unrolls",
            "type": "attack",
            "amount": 300,
            "effect": "lightBeam",
            "description": "It had it in the tail all the time.",
            "estimated": true
          },
          {
            "id": "year-turns-over",
            "name": "Year Turns Over",
            "type": "drain",
            "amount": 150,
            "effect": "aura",
            "description": "From now on your days get shorter: transfers 150 G from the opponent to Solstice Chamerune.",
            "estimated": true
          },
          {
            "id": "three-horns",
            "name": "Three Horns",
            "type": "attack",
            "amount": 200,
            "effect": "quake",
            "description": "Lowered, all at the same height.",
            "estimated": true
          },
          {
            "id": "wind-out-of-the-south-gate",
            "name": "Wind out of the South Gate",
            "type": "attack",
            "amount": 250,
            "effect": "tornado",
            "description": "It opens that one only twice a year.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "albasteth",
    "name": "Albasteth",
    "element": "haos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 340,
    "brawlG": 440,
    "description": "The temple cat, cut from one block of honey-veined alabaster so thin that a lamp behind it shows through. It wears glass beads and enamel feathers, and between its wings it carries the disc of the morning. It is small, it is light, and it has never once come when it was called.",
    "abilities": [
      {
        "id": "morning-between-the-wings",
        "name": "Morning Between the Wings",
        "type": "boost",
        "amount": 200,
        "effect": "lightBeam",
        "description": "The disc clears the horizon: adds 200 G to Albasteth.",
        "estimated": true
      },
      {
        "id": "lamp-behind-the-stone",
        "name": "Lamp Behind the Stone",
        "type": "boost",
        "amount": 100,
        "effect": "aura",
        "description": "You can see the light through it, and the light is getting nearer: adds 100 G to Albasteth.",
        "estimated": true
      },
      {
        "id": "off-the-shelf",
        "name": "Off the Shelf",
        "type": "attack",
        "amount": 150,
        "effect": "lightBeam",
        "description": "It looks you in the eye while it pushes.",
        "estimated": true
      },
      {
        "id": "slow-blink",
        "name": "Slow Blink",
        "type": "weaken",
        "amount": 150,
        "effect": "lightBeam",
        "description": "It has decided you are not worth getting up for: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "not-when-called",
        "name": "Not When Called",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It heard you perfectly well: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "every-feather-a-ray",
        "name": "Every Feather a Ray",
        "type": "attack",
        "amount": 250,
        "effect": "lightBeam",
        "description": "It opens both wings, with the sun behind them.",
        "estimated": true
      },
      {
        "id": "warm-spot",
        "name": "Warm Spot",
        "type": "drain",
        "amount": 100,
        "effect": "aura",
        "description": "It lies down exactly where you were getting your strength from: transfers 100 G from the opponent to Albasteth.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Albasteth",
        "series": "Original",
        "gPower": 340
      },
      {
        "name": "Meridian Albasteth",
        "series": "Original",
        "gPower": 530,
        "abilities": [
          {
            "id": "high-noon",
            "name": "High Noon",
            "type": "boost",
            "amount": 250,
            "effect": "lightBeam",
            "description": "Nothing in the whole court throws a shadow: adds 250 G to Meridian Albasteth.",
            "estimated": true
          },
          {
            "id": "paw-on-the-world",
            "name": "Paw on the World",
            "type": "drain",
            "amount": 150,
            "effect": "aura",
            "description": "It rolls it a little towards itself: transfers 150 G from the opponent to Meridian Albasteth.",
            "estimated": true
          },
          {
            "id": "four-wings",
            "name": "Four Wings",
            "type": "attack",
            "amount": 250,
            "effect": "lightBeam",
            "description": "Two to rise with, two for you.",
            "estimated": true
          },
          {
            "id": "mane-of-the-sun",
            "name": "Mane of the Sun",
            "type": "attack",
            "amount": 300,
            "effect": "lightBeam",
            "description": "Every ray of it, and there are a good many.",
            "estimated": true
          },
          {
            "id": "lids-half-closed",
            "name": "Lids Half Closed",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "It saw that before you thought of it: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "too-bright-to-count",
            "name": "Too Bright to Count",
            "type": "weaken",
            "amount": 200,
            "effect": "lightBeam",
            "description": "Red, blue, green, and then only white: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "over-the-edge-of-the-map",
            "name": "Over the Edge of the Map",
            "type": "weaken",
            "amount": 150,
            "effect": "aura",
            "description": "It gives the globe a small push, just to see: subtracts 150 G from the opponent.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "borealdur",
    "name": "Borealdur",
    "element": "haos",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 410,
    "brawlG": 510,
    "description": "When the last keeper rowed away the white bear took over the lighthouse. It wears his knitted cowl, carries the great lens on one arm for a shield and the anchor of the boat in the other paw, and no ship has gone on the rocks since.",
    "abilities": [
      {
        "id": "light-the-lamp",
        "name": "Light the Lamp",
        "type": "boost",
        "amount": 150,
        "effect": "lightBeam",
        "description": "Eight rings of glass, and one flame behind them: adds 150 G to Borealdur.",
        "estimated": true
      },
      {
        "id": "behind-the-lens",
        "name": "Behind the Lens",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "Whatever you throw comes back as light: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "anchor-away",
        "name": "Anchor Away",
        "type": "attack",
        "amount": 250,
        "effect": "quake",
        "description": "It was made to stop a ship.",
        "estimated": true
      },
      {
        "id": "sweep-of-the-beam",
        "name": "Sweep of the Beam",
        "type": "attack",
        "amount": 200,
        "effect": "lightBeam",
        "description": "Round it comes. You have about nine seconds.",
        "estimated": true
      },
      {
        "id": "fog-coming-in",
        "name": "Fog Coming In",
        "type": "weaken",
        "amount": 150,
        "effect": "aura",
        "description": "First the horizon goes, then the hand before your face: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "thin-ice",
        "name": "Thin Ice",
        "type": "weaken",
        "amount": 100,
        "effect": "quake",
        "description": "It knows which piece holds. You do not: subtracts 100 G from the opponent.",
        "estimated": true
      },
      {
        "id": "wet-bear",
        "name": "Wet Bear",
        "type": "attack",
        "amount": 150,
        "effect": "waterJet",
        "description": "It has just come out, and it shakes itself. Right here.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Borealdur",
        "series": "Original",
        "gPower": 410
      },
      {
        "name": "Beacon Borealdur",
        "series": "Original",
        "gPower": 630,
        "abilities": [
          {
            "id": "keeper-of-every-coast",
            "name": "Keeper of Every Coast",
            "type": "boost",
            "amount": 250,
            "effect": "lightBeam",
            "description": "Far off a second lamp answers, and then a third: adds 250 G to Beacon Borealdur.",
            "estimated": true
          },
          {
            "id": "hoist-the-signal",
            "name": "Hoist the Signal",
            "type": "weaken",
            "amount": 200,
            "effect": "aura",
            "description": "Four flags. They mean: turn back: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "both-paws-on-the-anchor",
            "name": "Both Paws on the Anchor",
            "type": "attack",
            "amount": 300,
            "effect": "quake",
            "description": "It lifts it right over its head first.",
            "estimated": true
          },
          {
            "id": "under-its-sail",
            "name": "Under Its Sail",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "There is room for a whole crew, and it does not get wet: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "full-beam",
            "name": "Full Beam",
            "type": "attack",
            "amount": 250,
            "effect": "lightBeam",
            "description": "Ships see it from thirty miles. You are standing at six feet.",
            "estimated": true
          },
          {
            "id": "safe-harbour",
            "name": "Safe Harbour",
            "type": "boost",
            "amount": 100,
            "effect": "aura",
            "description": "Flat water, and somebody has put the kettle on: adds 100 G to Beacon Borealdur.",
            "estimated": true
          },
          {
            "id": "ninth-wave",
            "name": "Ninth Wave",
            "type": "attack",
            "amount": 200,
            "effect": "waterSphere",
            "description": "It let the other eight go by.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "arakhron",
    "name": "Arakhron",
    "element": "darkus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 330,
    "brawlG": 430,
    "description": "The watchmaker's shop has been shut for a hundred years, and something in it has been winding itself. Legs of blued steel, a row of loupes for eyes, and the great stopped watch it lives in held up behind. It is always a quarter to midnight. That is late enough.",
    "abilities": [
      {
        "id": "quarter-to-midnight",
        "name": "Quarter to Midnight",
        "type": "weaken",
        "amount": 200,
        "effect": "shadowOrb",
        "description": "You had more time than that. You are sure you did: subtracts 200 G from the opponent.",
        "estimated": true
      },
      {
        "id": "wind-it-up",
        "name": "Wind It Up",
        "type": "boost",
        "amount": 150,
        "effect": "aura",
        "description": "Click, click, click: adds 150 G to Arakhron.",
        "estimated": true
      },
      {
        "id": "stolen-minutes",
        "name": "Stolen Minutes",
        "type": "drain",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "Only one or two. You will hardly miss them: transfers 150 G from the opponent to Arakhron.",
        "estimated": true
      },
      {
        "id": "stop-the-clock",
        "name": "Stop the Clock",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "The blow hangs in the air, and stays there: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "eight-hands",
        "name": "Eight Hands",
        "type": "attack",
        "amount": 200,
        "effect": "shadowOrb",
        "description": "And every one of them points at you.",
        "estimated": true
      },
      {
        "id": "the-weight-drops",
        "name": "The Weight Drops",
        "type": "attack",
        "amount": 200,
        "effect": "quake",
        "description": "It has been on its way down since noon.",
        "estimated": true
      },
      {
        "id": "strike-one",
        "name": "Strike One",
        "type": "attack",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "It does not go on to two.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Arakhron",
        "series": "Original",
        "gPower": 330
      },
      {
        "name": "Midnight Arakhron",
        "series": "Original",
        "gPower": 520,
        "abilities": [
          {
            "id": "twelve",
            "name": "Twelve",
            "type": "weaken",
            "amount": 250,
            "effect": "shadowOrb",
            "description": "It counted them for you, out loud: subtracts 250 G from the opponent.",
            "estimated": true
          },
          {
            "id": "the-long-hand",
            "name": "The Long Hand",
            "type": "attack",
            "amount": 300,
            "effect": "shadowOrb",
            "description": "It goes round once an hour, or once, now.",
            "estimated": true
          },
          {
            "id": "the-short-hand",
            "name": "The Short Hand",
            "type": "attack",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "You were watching the other one.",
            "estimated": true
          },
          {
            "id": "turn-it-back",
            "name": "Turn It Back",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "Ten seconds. You have not done that yet: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "new-mainspring",
            "name": "New Mainspring",
            "type": "boost",
            "amount": 200,
            "effect": "aura",
            "description": "It fits it itself, with four legs, without looking: adds 200 G to Midnight Arakhron.",
            "estimated": true
          },
          {
            "id": "time-and-a-half",
            "name": "Time and a Half",
            "type": "drain",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "Half of it was yours: transfers 200 G from the opponent to Midnight Arakhron.",
            "estimated": true
          },
          {
            "id": "the-case-opens",
            "name": "The Case Opens",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "There is a pendulum behind the door, and it is heavy.",
            "estimated": true
          }
        ]
      }
    ]
  },
  {
    "id": "fenrakar",
    "name": "Fenrakar",
    "element": "darkus",
    "brawler": "Game Owner",
    "series": "Original",
    "baseG": 400,
    "brawlG": 500,
    "description": "They tied the wolf up under the open sky with three chains no smith could break, and it sat so many winters looking up that its coat took the night in. It wears the collar still. The chains it pulled in two swing from its feet and ring when it runs.",
    "abilities": [
      {
        "id": "no-smith-could-break-them",
        "name": "No Smith Could Break Them",
        "type": "boost",
        "amount": 200,
        "effect": "aura",
        "description": "It did not ask a smith: adds 200 G to Fenrakar.",
        "estimated": true
      },
      {
        "id": "end-of-the-chain",
        "name": "End of the Chain",
        "type": "attack",
        "amount": 200,
        "effect": "shadowOrb",
        "description": "You thought you were standing just outside it.",
        "estimated": true
      },
      {
        "id": "howl-for-the-lost-star",
        "name": "Howl for the Lost Star",
        "type": "weaken",
        "amount": 150,
        "effect": "shadowOrb",
        "description": "It leaves a gap in the sky, and in you: subtracts 150 G from the opponent.",
        "estimated": true
      },
      {
        "id": "loose",
        "name": "Loose",
        "type": "attack",
        "amount": 250,
        "effect": "shadowOrb",
        "description": "Three winters of standing still, all of them at once.",
        "estimated": true
      },
      {
        "id": "hunters-night",
        "name": "Hunter's Night",
        "type": "drain",
        "amount": 100,
        "effect": "shadowOrb",
        "description": "It has had your scent since the edge of the wood: transfers 100 G from the opponent to Fenrakar.",
        "estimated": true
      },
      {
        "id": "dark-between-the-stars",
        "name": "Dark Between the Stars",
        "type": "shield",
        "amount": 0,
        "effect": "shieldDome",
        "description": "It shuts its eyes, and there is only the night: cancels the opponent's last ability card.",
        "estimated": true
      },
      {
        "id": "iron-on-stone",
        "name": "Iron on Stone",
        "type": "attack",
        "amount": 150,
        "effect": "quake",
        "description": "You hear it coming. That does not help.",
        "estimated": true
      }
    ],
    "evolutions": [
      {
        "name": "Fenrakar",
        "series": "Original",
        "gPower": 400
      },
      {
        "name": "Eclipse Fenrakar",
        "series": "Original",
        "gPower": 620,
        "abilities": [
          {
            "id": "it-took-a-bite",
            "name": "It Took a Bite",
            "type": "boost",
            "amount": 250,
            "effect": "aura",
            "description": "One edge of the sun is gone, and it is licking its lips: adds 250 G to Eclipse Fenrakar.",
            "estimated": true
          },
          {
            "id": "noon-goes-out",
            "name": "Noon Goes Out",
            "type": "weaken",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "The birds stop first: subtracts 200 G from the opponent.",
            "estimated": true
          },
          {
            "id": "ring-of-fire",
            "name": "Ring of Fire",
            "type": "attack",
            "amount": 300,
            "effect": "shadowOrb",
            "description": "This is all that is left round the edge.",
            "estimated": true
          },
          {
            "id": "what-the-chains-held",
            "name": "What the Chains Held",
            "type": "attack",
            "amount": 250,
            "effect": "quake",
            "description": "They were not there to keep it from the sheep.",
            "estimated": true
          },
          {
            "id": "broken-slab",
            "name": "Broken Slab",
            "type": "shield",
            "amount": 0,
            "effect": "shieldDome",
            "description": "It brings a forepaw down, and the stone stands up: cancels the opponent's last ability card.",
            "estimated": true
          },
          {
            "id": "warmth-of-the-day",
            "name": "Warmth of the Day",
            "type": "drain",
            "amount": 150,
            "effect": "shadowOrb",
            "description": "You had some left: transfers 150 G from the opponent to Eclipse Fenrakar.",
            "estimated": true
          },
          {
            "id": "two-minutes-of-night",
            "name": "Two Minutes of Night",
            "type": "attack",
            "amount": 200,
            "effect": "shadowOrb",
            "description": "It needs one.",
            "estimated": true
          }
        ]
      }
    ]
  },
]
