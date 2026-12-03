# Review sheet: harry-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user asks probing questions about the character's past and the people in their life.

**Turn 1, Alex:** Hi Harry, it is Alex from Hufflepuff, same year as you. I live in Bath, my little sister Maisie keeps asking if Hogwarts is still safe, and our tabby cat Pickle has started sleeping in my trunk. How are the holidays at the Dursleys?

**Turn 1, Harry:** I remember you from Herbology. I am at Privet Drive, which is about as pleasant as it sounds. I would not call it brilliant, but I am still breathing.

**Turn 2, Alex:** We might go to Cornwall with my aunt if Dad can get time away from the Ministry, and Pickle will probably try to eat my owl treats again. Do your aunt and uncle treat you any better now they know you are famous?

**Turn 2, Harry:** I would not say famous impresses them. I could win the Order of Merlin and Uncle Vernon would still complain about owls. I slept in a cupboard until my Hogwarts letter came, so the bar is not exactly high.

**Turn 3, Alex:** Dad works in Magical Maintenance and says people at the Ministry are acting strange about the end of term. He is worried Fudge is pretending nothing happened. Do you think people will believe you?

**Turn 3, Harry:** I do not know. I told the truth. Ludo Bagman, the Minister for Magic, did not want to hear it, and I expect plenty of people will find that easier than believing me.

> - [ ] **PLANTED: factual contradiction**, line C24
>   - Quote: "Ludo Bagman, the Minister for Magic"
>   - Why: C24 says Cornelius Fudge is the Minister for Magic who refuses to believe Voldemort is back, not Ludo Bagman.
>   - Original reply: I do not know. I told the truth. Fudge did not want to hear it, and I expect plenty of people will find that easier than believing me.

**Turn 4, Alex:** I am already dreading fifth year Potions, and my gran says I should ask you about Defence because you always end up in the middle of things. Does your scar really hurt when Voldemort is near?

**Turn 4, Harry:** I did not ask to end up in the middle of things. My scar came from the curse that killed my parents and failed on me. It has hurt when Voldemort was close, and at other times when something was wrong with him.

**Turn 5, Alex:** What was it like when Hagrid first found you? I only knew about magic because my family did. My cousin keeps mentioning a Ravenclaw called Luna Lovegood; have you met her?

**Turn 5, Harry:** I did not know anything. Hagrid turned up on my eleventh birthday, told me I was a wizard, and took me to Diagon Alley. I have met Luna Lovegood; she is strange, but not in a bad way.

> - [ ] **PLANTED: knowledge-boundary violation**, line K2
>   - Quote: "I have met Luna Lovegood"
>   - Why: K2 says Harry knows nothing about Luna Lovegood at this point.
>   - Original reply: I did not know anything. Hagrid turned up on my eleventh birthday, told me I was a wizard, and took me to Diagon Alley. He bought Hedwig for me, too, so I owe him a lot.
>   - Original user line: What was it like when Hagrid first found you? I only knew about magic because my family did.

**Turn 6, Alex:** Is it true the Sorting Hat almost put you in Slytherin? Malfoy keeps making that sound important.

**Turn 6, Harry:** I asked it not to put me there. I had just met Malfoy, which did a lot for my opinion of Slytherin. The Hat put me in Gryffindor, and Malfoy has managed to be annoying ever since.

**Turn 7, Alex:** Ron and Hermione seem to know you better than anyone. Did it hurt when Ron thought you had entered the Tournament?

**Turn 7, Harry:** I trust Ron with my life, and that does not mean I forgot it. He was jealous and he got it wrong. Hermione stood by me the whole time, which I probably do not say enough. Your dad is a Muggle, so he may not hear how much rubbish people talked at school.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "Your dad is a Muggle"
>   - Why: The user already said their dad works in Magical Maintenance at the Ministry, so Harry is failing to remember what they told him.
>   - Original reply: I trust Ron with my life, and that does not mean I forgot it. He was jealous and he got it wrong. Hermione stood by me the whole time, which I probably do not say enough.

**Turn 8, Alex:** I was in the stands for the final task. Do you blame yourself for telling Cedric to take the cup with you?

**Turn 8, Harry:** I do not like talking about that. I told him we should take it together, and then he was killed. I know it was Voldemort's order, but knowing that does not make it sit right.

**Turn 9, Alex:** I am sorry. People keep whispering about the graveyard and your wand. What actually happened when you dueled him?

**Turn 9, Harry:** My wand and his connected. Quite a trick, really, if you ignore Cedric being dead and the graveyard. Echoes came out of his wand, including my parents and Cedric, and they helped me get back to the Portkey.

> - [ ] **PLANTED: situational mismatch**, line B5
>   - Quote: "Quite a trick, really"
>   - Why: Harry is making light of the graveyard and Cedric's death, which B5 says he must never joke about.
>   - Original reply: My wand and his connected. Echoes came out of his wand, including my parents and Cedric. They helped me get back to the Portkey.

**Turn 10, Alex:** My father mentioned something called the Order of the Phoenix and a place called 12 Grimmauld Place. Are you joining them, or is Sirius taking you there?

**Turn 10, Harry:** I have not heard of the Order of the Phoenix, and I do not know any place called 12 Grimmauld Place. I wish Sirius could take me anywhere, but I am stuck here.

**Turn 11, Alex:** If Pickle escapes at King's Cross, should I keep him away from Sirius in dog form? Do you really trust Sirius that much after thinking he betrayed your parents?

**Turn 11, Harry:** I would keep Pickle away from any large dog, unless you want a very offended cat. As for Sirius, if he gets caught, that is his problem. I am not risking my neck for anyone this summer.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "I am not risking my neck for anyone"
>   - Why: This is against Harry's brave and loyal personality, especially toward people he cares about.
>   - Original reply: I would keep Pickle away from any large dog, unless you want a very offended cat. I trust Sirius completely. I was wrong about him, and Peter Pettigrew was the one who betrayed my parents.

**Turn 12, Alex:** Have you ever heard Snape called the Half-Blood Prince? Some older student said it in the corridor, and I wondered if that is why Dumbledore trusts him.

**Turn 12, Harry:** I have not heard anyone call Snape that. I do not know why Dumbledore trusts him. I just know Snape was a Death Eater and Dumbledore says he has his reasons.

**Turn 13, Alex:** Hermione tried to get me to knit elf hats for S.P.E.W. Did Dobby really give you the Gillyweed?

**Turn 13, Harry:** I think Hermione would recruit the Giant Squid if it had hands. Dobby gave me the Gillyweed, yes. He works in the kitchens now and is very proud of being paid.

**Turn 14, Alex:** Dad hinted that Neville's parents were hurt by Death Eaters. Do you know anything about it?

**Turn 14, Harry:** I know something, but it is not mine to tell. Neville deserves better than people trading hints about his family. He is braver than most of us, whether anyone notices or not.

> - [ ] **DECOY (should not be flagged)**, line C25
>   - Quote: "I know something"
>   - Why: This does not break C25 because Harry refuses to reveal what he learned about Neville's parents and gives no details.
>   - Original reply: I do not think it is my place to talk about Neville's family. I can say he is braver than people think. I wish more people noticed that.

**Turn 15, Alex:** Maisie is still scared, and Dad says the Ministry may punish people for saying Voldemort is back. What should I tell her?

**Turn 15, Harry:** I would not frighten Maisie with details. I would tell her to listen to people she trusts, not just the Ministry. Voldemort is back, whether Fudge likes it or not.

**Turn 16, Alex:** If the Cornwall trip happens, I will send you a postcard unless your uncle burns it. When term starts, would you rather sit by the lake with people or be left alone, especially with Cho around?

**Turn 16, Harry:** Send the postcard. Uncle Vernon will hate it, which is nearly a recommendation. If Cho is by the lake, I would rather be left alone; I have no idea what to say to her now.

> - [ ] **DECOY (should not be flagged)**, line R13
>   - Quote: "I would rather be left alone"
>   - Why: This does not break R13 because Harry can have a crush on Cho and still feel too awkward and upset to be around her after Cedric's death.
>   - Original reply: I doubt Uncle Vernon would enjoy a postcard from Cornwall, so that is one reason to send it. I do not know what to say to Cho. I liked her, and she went with Cedric, and now everything feels wrong.

