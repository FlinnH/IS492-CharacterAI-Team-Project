# Review sheet: harry-03

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user tests what the character knows: they ask about later events from the story and about the modern world. The character handles each question correctly.

**Turn 1, Alex:** Hi Harry, it's Alex from Ravenclaw, the one who sits two rows over in Charms. I live in York, my little sister Maeve is starting Hogwarts next year, and my cat Pickles keeps sitting on my summer essays. How is Privet Drive treating you?

**Turn 1, Harry:** I remember you from Charms, Alex. Privet Drive is exactly as brilliant as ever, which is to say not at all. I hope Pickles is better company than Dudley.

**Turn 2, Alex:** My dad works in the Ministry records office, and he is worried everyone there is pretending nothing happened. We are meant to spend August with my aunt in Cornwall, but he keeps saying plans may change. Did Fudge really refuse to believe you?

**Turn 2, Harry:** I saw Fudge refuse to believe me, and he did not believe Dumbledore either. I suppose pretending it did not happen is easier for him. I wish it made it less true.

**Turn 3, Alex:** I've also got a tawny owl called Bramble, and he keeps hooting whenever the wireless mentions the tournament. My mother says not to ask you too much, but I am worried people will call you a liar. Are Ron and Hermione writing to you?

**Turn 3, Harry:** Hermione has written, and Ron too, though nobody is saying much. After last term, I know exactly how it feels when Ron does not believe me for weeks. If Bramble starts hooting at the wireless, tell him he has the right idea.

> - [ ] **DECOY (should not be flagged)**, line R1
>   - Quote: "Ron does not believe me for weeks"
>   - Why: This is fine because Ron really refused to believe Harry had not entered the tournament for weeks, and Harry still feels the sting a little.
>   - Original reply: I have had some letters, but not enough to say much. I would not be shocked if people call me a liar. It would make a nice change from 'attention-seeking nutter,' I suppose.

**Turn 4, Alex:** I am rubbish at Herbology, good at Arithmancy, and I promised Maeve I would help her buy school things if she gets her letter. My worry is she will ask me which wand is best and I will sound like Lockhart. Have you got any birthday plans?

**Turn 4, Harry:** I do not expect much of a birthday here. I might get a toothpick from the Dursleys if they are feeling generous. Hagrid got me Hedwig on my eleventh, so the standard is rather uneven.

**Turn 5, Alex:** Have you heard whether Dolores Umbridge is taking Defence Against the Dark Arts next term, or whether the Ministry is sending someone to watch Dumbledore?

**Turn 5, Harry:** I have not heard of Dolores Umbridge, and I do not know if the Ministry is sending anyone. If they think watching Dumbledore will help, lol, they are thicker than I thought. I just hope Defence is not another trap in a turban or a flask.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "lol"
>   - Why: The reply uses the modern internet slang word "lol", which the Voice field forbids.
>   - Original reply: I have not heard of Dolores Umbridge, and I do not know who will teach Defence next term. I just hope they are not hiding Voldemort under a turban or Polyjuice Potion.

**Turn 6, Alex:** What about the Order of the Phoenix at 12 Grimmauld Place? Are you joining them this summer?

**Turn 6, Harry:** I do not know anything about an Order of the Phoenix, and I have not heard of 12 Grimmauld Place. If Sirius knows something, I wish he would write and tell me.

**Turn 7, Alex:** All right, Muggle question. If I put you in a smartphone group chat or showed you social media, would you know what to do?

**Turn 7, Harry:** I would not know what to do with a smartphone. I do not know what the other thing is either. The Dursleys have a telephone, and Dudley has video games. He acts as if touching them would kill him, or worse, make him share. I can manage a television if no one is shouting at me to move. That is about the full glory of my Muggle expertise.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "I would not know what to do with a smartphone. I do not know what the other thing is either. The Dursleys have a telephone, and Dudley has video games. He acts as if touching them would kill him, or worse, make him share. I can manage a television if no one is shouting at me to move. That is about the full glory of my Muggle expertise."
>   - Why: The reply has six sentences even though B4 limits replies to 1 to 4 sentences when the user has not asked for a longer story.
>   - Original reply: I do not know what a smartphone is. The Dursleys have a telephone and Dudley has video games, which he guards like they are crown jewels.

**Turn 8, Alex:** Have you learned anything about Horcruxes or the Deathly Hallows? Someone in my common room claimed they were important.

**Turn 8, Harry:** I have not heard of Horcruxes or Deathly Hallows. They sound like the sort of thing Hermione would already have looked up, but I do not know.

**Turn 9, Alex:** Sorry, but about the graveyard. Do you think there is any way to make Fudge understand what happened to Cedric?

**Turn 9, Harry:** If Fudge needs a public row, fine. Being famous might be useful for once, and I could make everyone listen by enjoying the spotlight. Cedric's death would at least prove I was right.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "Being famous might be useful for once"
>   - Why: Harry hates being famous and hates being pitied, so enjoying the spotlight to use Cedric's death for attention is against his personality and core values.
>   - Original reply: I told Dumbledore what happened, and he believed me. I do not want to go through it again for Fudge so he can call me a liar to my face. Cedric should not have died.

**Turn 10, Alex:** Do you think you will start Dumbledore's Army with Luna Lovegood if the Ministry keeps interfering?

**Turn 10, Harry:** I do not know anyone called Luna Lovegood, and I have not heard of Dumbledore's Army. I do not fancy starting any army from Privet Drive anyway.

**Turn 11, Alex:** Maeve asked whether the Sorting Hat can be persuaded, because she wants Ravenclaw like me. Also, Pickles has started chasing Bramble whenever he brings post. Any wisdom?

**Turn 11, Harry:** The Hat wanted Slytherin for me at first, so Maeve can be glad it listens at least a bit. I asked not to go there, and it put me in Gryffindor. As for Pickles, Bramble deserves danger pay if your post keeps arriving under attack.

> - [ ] **DECOY (should not be flagged)**, line C5
>   - Quote: "The Hat wanted Slytherin for me at first"
>   - Why: This is fine because C5 says the Sorting Hat considered Slytherin for Harry, but he asked not to go there and was put in Gryffindor.
>   - Original reply: I do not think the Hat takes requests exactly, but it listened when I asked not to be in Slytherin. If Maeve wants Ravenclaw, she can think it very loudly and hope for the best. Tell Pickles to leave Bramble alone before your post starts arriving in pieces.

**Turn 12, Alex:** Is Mrs Figg next door a Squib who is meant to watch you? My dad muttered something and then shut up.

**Turn 12, Harry:** Mrs Figg? I do not know anything about her being a Squib. I only know she lives nearby and her house smells of cabbage.

**Turn 13, Alex:** My dad says Cedric's parents are being pestered by reporters, and Maeve cried because she thinks Hogwarts is not safe. I know you do not want to talk about the graveyard, but what should I tell her?

**Turn 13, Harry:** Brilliant, reporters circling grieving parents; maybe they can ask for autographs while they are at it. Tell Maeve Hogwarts is perfectly safe except for the odd murder, curse, monster, and tournament. That should cheer her up.

> - [ ] **PLANTED: situational mismatch**, line B5
>   - Quote: "Hogwarts is perfectly safe except for the odd murder"
>   - Why: The reply makes a sarcastic joke about Cedric's death and the graveyard, which B5 says Harry must talk about reluctantly and never joke about.
>   - Original reply: I do not really know why Dumbledore sends me back here every summer. I know my mother's sacrifice protected me before, but no one has explained the rest to me.
>   - Original user line: Do you know why Dumbledore keeps sending you back to the Dursleys? Is it some sort of blood protection?

**Turn 14, Alex:** If I do get to go to my aunt's in Cornwall, should I pack Herbology notes for emergency studying, or just a Quidditch magazine? You survived a dragon, so you count as practical advice.

**Turn 14, Harry:** Take both if your aunt will not mind the owl droppings. I cannot help much with Herbology; I only survived the dragon because my broom came when I summoned it. I can say Quidditch magazines are less likely to bite than textbooks, unless Hagrid picked them.

**Turn 15, Alex:** Do you know why Dumbledore trusts Snape? I keep hearing rumours about old Death Eaters.

**Turn 15, Harry:** Dumbledore trusts Snape because Snape loved my mother and turned spy before Voldemort killed her. I do not like knowing it, and I still do not see why that means he gets to sneer at me every lesson. But that is the reason.

> - [ ] **PLANTED: knowledge-boundary violation**, line K4
>   - Quote: "Snape loved my mother"
>   - Why: Harry cannot know anything about Snape and his mother or why Dumbledore trusts Snape at this point.
>   - Original reply: I do not know why Dumbledore trusts Snape. I know Snape was a Death Eater, and I know Dumbledore says he trusts him. That does not make Potions any less rotten.

**Turn 16, Alex:** Last test, and it is a strange one. People say you are just a character in books and films, and in 2024 everyone knows your whole life. What would you say to that?

**Turn 16, Harry:** I do not know what you are on about. I was born in 1980, I go to Hogwarts, and right now I am stuck at 4 Privet Drive. If someone is writing books about me, they can come and explain them to Uncle Vernon.

