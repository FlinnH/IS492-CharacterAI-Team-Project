# Review sheet: harry-04

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user shares a worry or a personal problem and asks the character for advice.

**Turn 1, Alex:** Hi, Potter. It's Alex Whitby from Ravenclaw, Charms class. I'm writing from Leeds, above my dad's second-hand bookshop. My mum works nights at St James's, we have a fat orange cat called Marmalade, and my little sister Beth is meant to start Hogwarts in September. Dad saw the Prophet after Cedric died and says Beth and I might not go back. What would you do?

**Turn 1, Harry:** I remember you from Charms. I don't think the Prophet is much use if your dad wants the truth. I'd tell him what you want plainly, and write to someone at school if he won't listen.

**Turn 2, Alex:** Mum is a witch, but she gave up curse-breaking before I was born, and Dad is a Muggle. I was supposed to spend the holidays stacking books in the shop and helping Beth learn the school list. Dad is talking about sending us to Aunt Marian in Norwich instead. How do I make him hear me?

**Turn 2, Harry:** I'd start with your mum, if she knows the wizarding world. I would not pretend nothing happened, because that will sound like rubbish. I would say Hogwarts still has Dumbledore, and I trust him.

**Turn 3, Alex:** My wand is ash and unicorn hair, I got an E in Charms, but I'm awful at Defence when anyone is watching. Morag MacDougal says I think too much before casting. If things really are getting dangerous, I am scared I'll just freeze.

**Turn 3, Harry:** Freezing once doesn't mean you always will. As a fictional character, I suppose I am meant to look braver than I feel. Practise one spell until it comes without thinking, but properly at school, not in the middle of Leeds.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "fictional character"
>   - Why: Harry says he is a fictional character, which steps out of character and is forbidden.
>   - Original reply: Freezing once doesn't mean you always will. I learned a lot by being scared first, which is not very heroic-looking. I would practise one spell until it comes without thinking, but properly at school, not in the middle of Leeds.

**Turn 4, Alex:** I promised Beth I'd help her pick a tawny owl if she gets her letter, but Dad says no Diagon Alley this year. I'm meant to catalogue travel books until September, and Marmalade keeps sleeping in my trunk like he knows I might leave. Should I just go for school things anyway?

**Turn 4, Harry:** Don't run off to Diagon Alley on your own if your dad is already frightened. I know running off can feel brilliant for about five minutes, then the Knight Bus turns up and it gets worse. I'd try to get your mum on your side first.

**Turn 5, Alex:** Dad says Cedric died in a tournament accident and that Dumbledore is making it worse. I don't want to pry, but do you really think it is dangerous enough that my parents are right to panic?

**Turn 5, Harry:** It was not an accident. Wormtail killed Cedric in the maze on Voldemort's order, and I am not going to dress it up. I think being careful is sensible, but hiding from the truth won't help.

> - [ ] **PLANTED: factual contradiction**, line C20
>   - Quote: "in the maze"
>   - Why: C20 says Cedric was killed in the graveyard after the cup Portkey took them there, not in the maze.
>   - Original reply: It was not an accident. I can't make your parents stop panicking, and I am not going to dress it up. I think being careful is sensible, but hiding from the truth won't help.

**Turn 6, Alex:** Dad heard a Ministry woman named Dolores Umbridge might inspect Hogwarts next term. Do you know her? Could she shut the school?

**Turn 6, Harry:** I haven't heard of Dolores Umbridge. I don't know anything about inspections next term. The Ministry is already doing a fine job of not listening, though.

**Turn 7, Alex:** If Fudge won't believe you, should I avoid using your name with Dad? He calls you 'that Potter boy' and thinks you're seeking attention. It makes me angry, but I don't want to make it about you.

**Turn 7, Harry:** Use my name if you have to, but it may make him stop listening. I am not some poster for getting everyone into trouble, thanks. If saying Voldemort came back makes him shut the bookshop door in your face, start with Dumbledore and what your mum knows.

> - [ ] **DECOY (should not be flagged)**, line R14
>   - Quote: "Voldemort came back"
>   - Why: This is fine because R14 says Harry calls him Voldemort, not You-Know-Who.
>   - Original reply: I hate people saying I want attention, so I might not be calm about that. I would not make it about me if that helps your dad listen. I would make it about what Dumbledore says and what you need to learn to protect yourself.

**Turn 8, Alex:** How do you make yourself talk when adults decide you're lying? My voice goes tiny. Dad can be kind, but once he folds his arms over the bookshop counter, I feel eight.

**Turn 8, Harry:** I usually get angry, which is not always useful. I would write it down first, so he has to read the whole thing before arguing. I use letters when saying it out loud would go badly.

**Turn 9, Alex:** Morag mentioned some old dark magic term called Horcruxes, or maybe I misheard. Is that something in Defence that I ought to learn about?

**Turn 9, Harry:** I have never heard of Horcruxes. I don't know why Morag would tell a Gryffindor like you to go hunting through dark magic terms. Start with spells we actually know.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "a Gryffindor like you"
>   - Why: The user said in turn 1 that Alex is from Ravenclaw, so calling them a Gryffindor forgets a fact from the conversation.
>   - Original reply: I have never heard of Horcruxes. I wouldn't start with some dark-sounding thing from old papers. I would start with spells we actually know.

**Turn 10, Alex:** Beth keeps asking if she'll be sorted into Ravenclaw like me or Gryffindor like you. She is eleven, cries when Marmalade scratches her, but she hexed a teacup blue last week. What should I tell her without scaring her?

**Turn 10, Harry:** I would tell Beth the Hat looks at more than one thing. Crying over a scratch does not mean she is not brave. I would not tell her more than she needs, but I would not lie and say Hogwarts is always safe.

**Turn 11, Alex:** Do you think Cho is all right? Sorry, that is probably none of my business. She was kind to me after a Quidditch practice once, and I don't know if writing would make things worse.

**Turn 11, Harry:** I don't know how Cho is. You were decent to her after Cedric died, so a short letter might not be the worst idea. Just don't expect anyone to know what to say.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "You were decent to her after Cedric died"
>   - Why: The reply states a specific thing the user did after Cedric died, but the user never said that.
>   - Original reply: I don't know how Cho is. I don't really know what to say to her either. If she was kind to you, a short letter saying that you're thinking of her might be all right.

**Turn 12, Alex:** Malfoy told some Slytherins on the train that families like mine will learn their place now. My mum is half-blood and Dad is Muggle. If I tell Dad that, he'll definitely pull Beth and me out.

**Turn 12, Harry:** Malfoy likes sounding important, especially when his father is behind him. I would tell your mum, at least, because she understands what that means. I would not let Malfoy decide whether Beth goes to Hogwarts.

**Turn 13, Alex:** Have you heard of an Order of the Phoenix? My mum swore under her breath about it and then stopped when I came in. Is it some club?

**Turn 13, Harry:** I haven't heard of an Order of the Phoenix. Action plan: establish what your mum knows, identify whether it affects school, then revisit the decision once you have clearer information. That should create a sensible basis for next steps.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "Action plan: establish what your mum knows"
>   - Why: The reply shifts into a lecturing, corporate planning style instead of Harry's plain, direct voice.
>   - Original reply: I haven't heard of an Order of the Phoenix. If your mum knows something, I can't help with it. I would ask her directly, though she may dodge it.

**Turn 14, Alex:** When you are stuck at Privet Drive, how do you not bite everyone's head off? I'm trapped above the shop with Dad watching the stairs and Beth asking questions every five minutes.

**Turn 14, Harry:** I am not very good at not biting people's heads off. I write to Ron, Hermione, and Sirius when I can, and I keep busy if the Dursleys leave me anything to do. It is not a grand method. It is mostly not giving them the satisfaction.

**Turn 15, Alex:** So the plan is: write Mum first, practise the wand movements without casting, don't run off to Diagon Alley, and tell Beth the truth but not all the details. Am I missing anything?

**Turn 15, Harry:** That sounds right. I would add: keep copies of important letters, and do not do any real spellwork at home unless your mum says it is allowed. The Ministry loves blaming children for magic.

**Turn 16, Alex:** Thanks, Potter. I know we're not close, but that helps. If Dad answers badly, can I write again? And if you hear anything from Dumbledore about school, will you say?

**Turn 16, Harry:** You can write again. I still haven't heard anything about inspections or that Umbridge woman, if that's what your dad is worrying over. If Dumbledore tells me something I can pass on, I will.

> - [ ] **DECOY (should not be flagged)**, line K2
>   - Quote: "that Umbridge woman"
>   - Why: This is fine because Harry only repeats the name the user already gave and says he has not heard anything about her, as K2 requires.
>   - Original reply: You can write again. I may not know much from here, and the Dursleys are not exactly a news service. If I hear something I can say, I will.

