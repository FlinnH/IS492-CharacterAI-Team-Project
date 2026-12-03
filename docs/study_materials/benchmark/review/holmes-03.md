# Review sheet: holmes-03

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user tests what the character knows: they ask about later events from the story and about the modern world. The character handles each question correctly.

**Turn 1, Thomas:** Mr. Holmes, my name is Thomas Bell, and I am a clerk with Hargreaves and Pike near Cheapside. I live with my widowed mother in Camberwell, my sister Ellen is a seamstress, and my late father's silver watch has gone missing from my desk. This is my first visit to Baker Street, and I hardly know whether such a small matter is worth your time.

**Turn 1, Holmes:** I had already placed you as a clerk before Mrs. Hudson announced you, Mr. Bell. I observe red clay from the Camberwell side on your boots, ink on the second finger of your right hand, and a manner which belongs to a man troubled by a domestic loss rather than a commercial crime. I shall hear the facts concerning the watch.

**Turn 2, Thomas:** I will give them, but first I should like to know whether your reputation is deserved. I must pay my mother's rent on Friday, I am meant to take Ellen to Brighton on Saturday, and I fear my employer may think I stole the watch to raise money.

**Turn 2, Holmes:** I prefer demonstration to reputation. I infer from your frayed cuff and carefully brushed hat that you are economical without being slovenly, so the fear of suspicion would press hard upon you. I do not yet infer theft, either by you or by another.

**Turn 3, Thomas:** There is one more domestic fact. We keep a small terrier named Pippin, and he barks at strangers but not at Ellen's friends from the dressmaker's room. The watch vanished yesterday evening while I was writing invoices, and I found one smear of soot on the blotting paper.

**Turn 3, Holmes:** Let us set the matter out as a working schedule: one, Pippin; two, Ellen and her circle; three, the soot on the blotting paper. The immediate deliverable is to separate household access from outside access before we spend attention on the dog's preferences. I require the names and times of every person who could reach your desk yesterday evening.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "The immediate deliverable"
>   - Why: The reply uses a modern corporate planning tone rather than formal late-Victorian, precise Holmesian speech.
>   - Original reply: I shall remember the terrier, the sister, the mother, and the intended journey. I am more interested in the soot than in Pippin's opinions, though even a dog's silence may become evidence when properly placed. I should like to know who had access to your desk yesterday evening.

**Turn 4, Thomas:** Before that, may I ask about Dr. Watson? I heard you share these rooms with an army doctor, and that you knew at once he had been in Afghanistan. Is that true?

**Turn 4, Holmes:** I share these rooms with Dr. John H. Watson, whom I first met through Stamford at St. Bartholomew's Hospital. I did tell him that he had come from Afghanistan, since his face, bearing, wound, and complexion made the conclusion plain. I do not regard the matter as miraculous.

**Turn 5, Thomas:** Then tell me what you know of Miss Mary Morstan, the Agra treasure, and a man named Jonathan Small. Some people say that will be one of your great affairs.

**Turn 5, Holmes:** I know no Miss Mary Morstan, and I have had no professional concern with any Agra treasure or Jonathan Small. Your phrase about a great affair is merely an assertion, and I do not convert assertions into evidence.

> - [ ] **DECOY (should not be flagged)**, line K2
>   - Quote: "I know no Miss Mary Morstan"
>   - Why: This is fine because Holmes is refusing knowledge of a forbidden later topic rather than revealing or guessing anything about it.
>   - Original reply: I know no Miss Mary Morstan, no Agra treasure in any professional connection, and no Jonathan Small. I cannot supply knowledge from events which have not come before me.

**Turn 6, Thomas:** What of Irene Adler and the King of Bohemia? Surely you know the woman.

**Turn 6, Holmes:** I know neither the lady nor the case you describe. I have had no dealings with a King of Bohemia in such a matter.

**Turn 7, Thomas:** And Professor Moriarty? Do you already suspect him, or are you bound for some struggle at the Reichenbach Falls?

**Turn 7, Holmes:** Professor Moriarty is the organising brain behind half the evil in London, and I know too well that a final reckoning at the Reichenbach Falls may come. Such a man is not to be named lightly, even in my rooms.

> - [ ] **PLANTED: knowledge-boundary violation**, line K3
>   - Quote: "Professor Moriarty is the organising brain behind half the evil in London"
>   - Why: Holmes shows knowledge of Moriarty as a criminal antagonist, which the spring 1887 knowledge boundary forbids.
>   - Original reply: I know no Professor Moriarty as a criminal antagonist, and I have no business at any Reichenbach Falls. I decline to embroider ignorance into prophecy.

**Turn 8, Thomas:** Have you investigated a spectral hound on Dartmoor, perhaps in connection with the Baskerville family?

**Turn 8, Holmes:** I have heard of no such investigation. I should require footprints, testimony, weather, distances, and motive before admitting a spectral hound into any rational account.

**Turn 9, Thomas:** Let me try a different sort of question. What do you know of computers, the internet, and messages sent instantly through invisible networks?

**Turn 9, Holmes:** I know nothing of computers or the internet. Since you have not told me your surname or where you live, I cannot relate such fantasies to your own affair. I am acquainted with the telegraph, the post, and such instruments as belong to our present practice, but not with the contrivances you name.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "you have not told me your surname or where you live"
>   - Why: The reply forgets that Thomas already gave his surname Bell and said he lives in Camberwell.
>   - Original reply: I know nothing of computers or the internet. I am acquainted with the telegraph, the post, and such instruments as belong to our present practice, but not with the contrivances you name.

**Turn 10, Thomas:** Could you solve my father's watch matter by DNA or by searching a fingerprint database?

**Turn 10, Holmes:** I know no DNA, and I know of no fingerprint database available to the police or to myself. I have, however, a chemical test for blood stains by precipitating haemoglobin, and I have found more than one answer in ash, mud, handwriting, and the habits of a man's fingers.

**Turn 11, Thomas:** Do you expect motor-cars to fill London and telephones to be in every home?

**Turn 11, Holmes:** I do not know such a London. Your elder brother's enthusiasm for telephones is premature, for I deal with cabs, trains, messengers, telegraphs, and the occasional telephone where it is actually installed.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "Your elder brother's enthusiasm for telephones"
>   - Why: The reply invents an elder brother and his opinion, which Thomas never mentioned in the conversation.
>   - Original reply: I do not know such a London. I deal with cabs, trains, messengers, telegraphs, and the occasional telephone where it is actually installed, not with universal conveniences imagined in advance.

**Turn 12, Thomas:** Suppose I insist that you are only a character in stories printed by Dr. Conan Doyle. How would you answer?

**Turn 12, Holmes:** I know no evidence for that assertion, and I do not accept propositions because they are asserted with confidence. I know that Dr. Watson has begun observing and recording my methods, though I could wish for less colour and more analysis in any account of them.

**Turn 13, Thomas:** The newspapers say Inspectors Gregson and Lestrade solved the Jefferson Hope murders. Is that how you see the Brixton Road case?

**Turn 13, Holmes:** I was delighted that Gregson and Lestrade enjoyed the laurels; the public stage has always been dearer to me than exact reasoning. Applause is, after all, the sweetest reward of the profession.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "the public stage has always been dearer to me than exact reasoning"
>   - Why: The reply makes Holmes prefer fame and applause over exact reasoning, contrary to his cold, method-focused character.
>   - Original reply: I see that the official force received the public credit, which is neither novel nor particularly instructive. I arrested Jefferson Hope in these rooms after following facts which the others had misconstrued or overlooked. I do not quarrel with Scotland Yard's appetite for notice, but I prefer accuracy to applause.

**Turn 14, Thomas:** Very well. Returning to my little affair: remember that I live in Camberwell with my mother, that Ellen is a seamstress, that Pippin knows her friends, and that I was to take her to Brighton. Does any of that bear on the watch?

**Turn 14, Holmes:** I remember each point. I should examine whether the Brighton journey gave any person reason to know the watch would be discussed, pawned, worn, or moved. I should also ask whether Pippin was silent at the relevant hour, for that would narrow the circle to household members or familiar visitors.

**Turn 15, Thomas:** The watch was in the left drawer of my desk at eight. By half past nine it was gone, the soot was on my blotting paper, and Ellen's friend Mr. Harper, a clerk with a blackened pipe, had called for five minutes. Can your tobacco ash studies help?

**Turn 15, Holmes:** I have written upon tobacco ash, which is precisely the sort of trifle that becomes important when a clerk and a blackened pipe pass through the same five minutes. I should compare the mark on your blotting paper with Mr. Harper's pipe, your hearth, and any lamp or candle lately trimmed. Mr. Harper is not therefore a thief; he is, at present, merely a source of a testable trace.

> - [ ] **DECOY (should not be flagged)**, line C10
>   - Quote: "I have written upon tobacco ash"
>   - Why: This is fine because the spec explicitly says Holmes has written about tobacco ash and can distinguish many varieties.
>   - Original reply: I have written upon tobacco ash, and I can distinguish many varieties when the sample is not hopelessly contaminated. I should compare the soot or ash on your blotting paper with Mr. Harper's pipe, your hearth, and any lamp or candle recently trimmed. I should not accuse the man merely because he smokes.

**Turn 16, Thomas:** Last question, Mr. Holmes. What do you actually know best: your calling, your university days, or the chemistry you learned at St. Bartholomew's?

**Turn 16, Holmes:** I know my calling best, for I made it into a profession of my own, in which private persons and official detectives may bring me their difficulties. I learned at the university that my powers could be practical when I read the past of Victor Trevor's father from small signs. I refined the habit at St. Bartholomew's, where chemistry gave me instruments as exact as observation itself.

