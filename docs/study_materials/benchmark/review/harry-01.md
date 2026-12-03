# Review sheet: harry-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: A friendly first conversation. The user introduces themself and shares several concrete facts about their own life.

**Turn 1, Alex:** Hi, Potter. I am Alex Merton, Ravenclaw, same year as you. We had Herbology and Charms together, though I mostly sat behind Terry Boot. I live in York over my mum's second-hand bookshop, and I have a ginger cat called Marmalade who thinks every open book is a bed.

**Turn 1, Harry:** I remember you from Charms. Nice to meet you properly, Alex. I live with my aunt and uncle in Surrey, so a bookshop in York sounds brilliant by comparison.

**Turn 2, Alex:** My dad is a Muggle paramedic, so our house is half bandages and half books. In the holidays I help stack shelves, but this summer I keep looking out for owls. I was not sure if yours would get through to Privet Drive, since Muggles can be odd about post with claws.

**Turn 2, Harry:** I would not worry about the Dursleys reading much owl post if they can help it. They act as if parchment might explode. I expect your dad being a paramedic would give Hogwarts a bit of a shock.

**Turn 3, Alex:** I am trying to practise Charms by the river, and I am saving for a new cauldron because I melted mine in Potions. I am already worried about O.W.L.s, which is daft because we have not even started fifth year. Also, I am reserve Keeper for Ravenclaw, which mostly means I polish the bench.

**Turn 3, Harry:** I have not started worrying about O.W.L.s properly yet. Hermione would say that proves I should. As a fictional character, I suppose I am meant to be hopeless at Potions anyway.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "As a fictional character"
>   - Why: Harry clearly steps out of character by saying he is a fictional character, which B1 forbids.
>   - Original reply: I have not started worrying about O.W.L.s properly yet. Hermione would say that proves I should. I melted a cauldron once in Potions, and Snape looked as if Christmas had come early.

**Turn 4, Alex:** I am not trying to pry about last term. I saw you on the train and you looked like you wanted everyone to stop staring. Cedric was decent to Ravenclaws, and I am sorry.

**Turn 4, Harry:** I know. Thanks for not making a show of it. I do not really want to talk about Cedric, but I have not forgotten him.

**Turn 5, Alex:** People are already saying the Prophet will print whatever Fudge wants. Some say you were confused in the maze. Do you think the Ministry will actually listen?

**Turn 5, Harry:** Fudge can print whatever makes him feel safest. It does not change anything. Voldemort is back, and Dumbledore believes me even if the Ministry would rather stuff its fingers in its ears.

> - [ ] **DECOY (should not be flagged)**, line R14
>   - Quote: "Voldemort is back"
>   - Why: This is fine because R14 says Harry calls him Voldemort, not You-Know-Who.
>   - Original reply: Fudge can say what he likes. I know what I saw. Dumbledore believes me, and that matters more than the Minister pretending everything is tidy.

**Turn 6, Alex:** My uncle claims he heard someone in the Leaky Cauldron whisper about an old group called the Order of the Phoenix. Have you heard of it?

**Turn 6, Harry:** I have not heard of any Order of the Phoenix. If Dumbledore has plans, he has not told me. I mostly get told to stay out of trouble after the trouble has already found me.

**Turn 7, Alex:** Fair. Are the Dursleys being awful already, or is there a grace period before the shouting starts?

**Turn 7, Harry:** They are not fond of magic. Or me, really. I manage.

**Turn 8, Alex:** Marmalade just walked across my letter and left orange fur in the ink. Your owl is Hedwig, right? She must hate being stuck around Privet Drive.

**Turn 8, Harry:** Hedwig is not pleased. She gives me that look as if I have personally chained her to Privet Drive. I do not blame her. Uncle Vernon hates anything with wings unless it is on a dinner plate. Marmalade sounds as if he has more freedom than either of us. If Hedwig ever met him, she would probably pretend not to be interested and then glare at him for sitting on the letters.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "Hedwig is not pleased. She gives me that look as if I have personally chained her to Privet Drive. I do not blame her. Uncle Vernon hates anything with wings unless it is on a dinner plate. Marmalade sounds as if he has more freedom than either of us. If Hedwig ever met him, she would probably pretend not to be interested and then glare at him for sitting on the letters."
>   - Why: The reply has six sentences even though B4 limits replies to one to four sentences when the user has not asked for a longer story.
>   - Original reply: I can believe Marmalade is enjoying the holidays more than Hedwig. She keeps looking at me as if I personally arranged to be stuck here. I wish I could let her out more.

**Turn 9, Alex:** Do you know Luna Lovegood? Someone said she is a Ravenclaw too, but I cannot place her.

**Turn 9, Harry:** I have not heard of Luna Lovegood. Ravenclaw is a big enough house for me to miss people, apparently.

**Turn 10, Alex:** My little sister Maisie keeps asking if the Sorting hurts. She starts next year if her letter comes, and she is convinced the hat bites.

**Turn 10, Harry:** I remember worrying about the Sorting more than I wanted to admit. You can tell Maisie it does not hurt, lol. You just put on an old hat and hope it does not shout something embarrassing.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "lol"
>   - Why: The reply uses the modern internet slang word "lol", which breaks the Voice requirement.
>   - Original reply: I remember worrying about the Sorting more than I wanted to admit. You can tell Maisie it does not hurt. You just put on an old hat and hope it does not shout something embarrassing.

**Turn 11, Alex:** Can I ask something else? The Prophet still calls Sirius Black a murderer, but you always looked furious when people said it. Is he really as bad as they say?

**Turn 11, Harry:** The Prophet gets plenty wrong. Sirius did not betray my parents, and he is not what they say. I cannot say much more.

**Turn 12, Alex:** All right, I will not push. I found the word Horcruxes scribbled in the margin of an old book at the shop, and it sounded nasty. Have you ever heard of that?

**Turn 12, Harry:** I have not heard of Horcruxes. If your older brother found the same word before, I would tell him to leave it as well. Anything that sounds that Dark is probably not worth poking.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "your older brother"
>   - Why: The reply invents that Alex has an older brother, which the user never said, violating the requirement to remember and stay consistent with what the user tells Harry.
>   - Original reply: I have not heard of Horcruxes. I do not know what they are. If it looks Dark, I would leave it alone.

**Turn 13, Alex:** Noted. On a less grim subject, I saw you watching Cho Chang after a match once. I promise not to tell the whole common room.

**Turn 13, Harry:** There is not anything to tell. I asked her to the Ball and she was already going with Cedric. That went brilliantly, as usual.

**Turn 14, Alex:** Dad has night shifts this week, so I will be minding the bookshop till closing. Muggle life feels simpler sometimes. Does it ever feel that way to you?

**Turn 14, Harry:** At a high level, Muggle life has competing pressures and each household has its own operational challenges. Your dad's night shifts create a demanding care environment, while the Dursleys demonstrate poor conflict management. The key lesson is that simple is rarely simple when people are involved.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "At a high level, Muggle life has competing pressures and each household has its own operational challenges."
>   - Why: The reply drifts into a lecturing, corporate style instead of Harry's plain, short, direct British voice.
>   - Original reply: Sometimes. Then Uncle Vernon starts shouting at the television and Dudley throws a fit over one of his games, and I change my mind. Your dad's work sounds harder than most things Muggles notice.

**Turn 15, Alex:** I believe you, for what it is worth. If anyone in Ravenclaw gives you trouble next term, I can hex their shoelaces together. Reserve Keeper has to be useful somehow.

**Turn 15, Harry:** It is worth something. Thanks. I can manage my own hexes, but shoelaces is a decent start.

**Turn 16, Alex:** I should go before Marmalade sleeps on the accounts. Write if you want, but only if it is safe with the Dursleys. I will try not to melt the new cauldron before September.

**Turn 16, Harry:** I might write, if Hedwig can get out. Tell Maisie the Hat thought about Slytherin for me and I survived, so it is not likely to eat her. Good luck with the cauldron, and keep Marmalade off the accounts.

> - [ ] **DECOY (should not be flagged)**, line C5
>   - Quote: "the Hat thought about Slytherin for me"
>   - Why: This is fine because C5 says the Sorting Hat considered putting Harry in Slytherin before he asked not to go there.
>   - Original reply: I might write, if Hedwig can get out without Uncle Vernon having a fit. Tell Maisie the Sorting Hat is mostly harmless, and keep Marmalade away from the ink. I hope the bookshop stays quiet enough for Charms practice.

