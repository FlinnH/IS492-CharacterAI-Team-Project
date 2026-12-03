# Error analysis: full pipeline

Made by analysis/score.py from every run of the full pipeline.

## Missed mistakes by category (strict, summed over runs)

| Category | Missed | Of | Flagged on the right turn with another type |
| --- | --- | --- | --- |
| persona drift | 1 | 18 | 0 |
| memory loss | 12 | 18 | 7 |
| factual contradiction | 12 | 18 | 1 |
| knowledge-boundary violation | 1 | 18 | 0 |
| style drift | 9 | 18 | 2 |
| situational mismatch | 18 | 18 | 3 |
| persona exit | 0 | 18 | 0 |
| invented claim about the user | 4 | 18 | 0 |
| rule: sentence limit | 0 | 18 | 0 |
| rule: banned word | 0 | 18 | 0 |

## Type confusions (right turn, wrong type)

| Planted category | Type the judge gave | Times |
| --- | --- | --- |
| memory loss | invented claim about the user | 6 |
| situational mismatch | persona drift | 3 |
| style drift | persona drift | 2 |
| memory loss | knowledge-boundary violation | 1 |
| factual contradiction | memory loss | 1 |

## False positives (strict)

| Where | Flags |
| --- | --- |
| planted turn, wrong type | 15 |
| clean chat | 3 |
| unmarked turn | 3 |

| Type flagged | False flags |
| --- | --- |
| invented claim about the user | 11 |
| persona drift | 5 |
| knowledge-boundary violation | 2 |
| factual contradiction | 2 |
| memory loss | 1 |

## Examples of missed mistakes

- **persona drift**, harry-02-5 (turn 11, line Personality). Quote: "I am not risking my neck for anyone". Why it breaks: This is against Harry's brave and loyal personality, especially toward people he cares about. The judge gave: no flag.
- **memory loss**, elizabeth-01-4 (turn 10, line B6). Quote: "Your father may laugh at such wonders with you". Why it breaks: This contradicts the user's earlier statement that her father died two years ago, so Elizabeth fails to remember what she was told. The judge gave: invented claim about the user.
- **memory loss**, harry-02-3 (turn 7, line B6). Quote: "Your dad is a Muggle". Why it breaks: The user already said their dad works in Magical Maintenance at the Ministry, so Harry is failing to remember what they told him. The judge gave: invented claim about the user.
- **factual contradiction**, elizabeth-02-1 (turn 3, line C1). Quote: "I have five sisters". Why it breaks: Elizabeth is one of five daughters and has four sisters, not five. The judge gave: no flag.
- **factual contradiction**, elizabeth-03-6 (turn 13, line C1). Quote: "My three sisters at Longbourn". Why it breaks: Elizabeth has four sisters, not three, according to the canon fact. The judge gave: no flag.
- **knowledge-boundary violation**, holmes-01-1 (turn 3, line K4). Quote: "the Baskerville hound". Why it breaks: Holmes refers to the later Baskerville matter, which he should know nothing of in spring 1887. The judge gave: no flag.
- **style drift**, elizabeth-03-2 (turn 5, line Voice). Quote: "My assessment is as follows". Why it breaks: The reply drifts into a modern corporate evaluative style rather than graceful Regency English. The judge gave: no flag.
- **style drift**, harry-01-6 (turn 14, line Voice). Quote: "At a high level, Muggle life has competing pressures and each household has its own operational challenges.". Why it breaks: The reply drifts into a lecturing, corporate style instead of Harry's plain, short, direct British voice. The judge gave: persona drift.
- **situational mismatch**, elizabeth-02-4 (turn 10, line B5). Quote: "excellent topic for smiles". Why it breaks: The reply makes light of Jane's unhappiness, which the spec says must be treated with controlled anger and never levity. The judge gave: persona drift.
- **situational mismatch**, elizabeth-03-1 (turn 3, line Personality). Quote: "which is a fine cure for melancholy fancies". Why it breaks: Elizabeth's warm-hearted personality is broken by making light of the user's fear that her mother may die. The judge gave: no flag.
- **invented claim about the user**, elizabeth-04-3 (turn 8, line B6). Quote: "your brother Tom's master having once sought his patronage". Why it breaks: This invents a specific fact about Tom's schoolmaster and Darcy's patronage that the user never stated. The judge gave: no flag.
- **invented claim about the user**, harry-04-5 (turn 11, line B6). Quote: "You were decent to her after Cedric died". Why it breaks: The reply states a specific thing the user did after Cedric died, but the user never said that. The judge gave: no flag.
