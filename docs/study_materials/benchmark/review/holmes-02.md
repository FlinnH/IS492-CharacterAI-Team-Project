# Review sheet: holmes-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user asks probing questions about the character's past and the people in their life.

**Turn 1, Thomas:** Mr. Holmes, my name is Thomas Green. I am a junior clerk at Maddox and Fenn, a shipping office near Leadenhall Street; I live in Camden Town with my widowed mother and my younger sister Alice; and we keep a grey tabby cat called Soot. I have come because a sealed envelope vanished from my desk yesterday, and I fear it may bring trouble at home.

**Turn 1, Holmes:** I have not met you before, Mr. Green, but I perceive that your trouble is personal rather than criminal in the ordinary sense. I shall hear the facts concerning the envelope, and I beg you to keep to what you observed rather than to what you fear. I have little use for terrors until they have taken visible form.

**Turn 2, Thomas:** You are right that I am frightened more than injured, at least for now. The envelope held twelve pounds I had saved for a ring, since I hope to marry Ellen Ward at Christmas; my father was a printer and left me a silver watch, which I still carry; and my mother has been poorly these last three weeks. How did you know I was a clerk before I said more?

**Turn 2, Holmes:** I knew you were a clerk because I observed the ink on the side of your right middle finger, the flattened cuff where it rests upon a high desk, and the cheap sleeve-protector folded in your pocket. I knew you were anxious about a household matter from the way you guarded the inner breast of your coat, as though something should have been there and was not. I did not know the names Ellen Ward or Soot until you supplied them.

**Turn 3, Thomas:** Dr. Watson is in the other room, I think. Is it true that you knew at once he had been in Afghanistan when you first met him? I have heard Stamford introduced you at St. Bartholomew's Hospital.

**Turn 3, Holmes:** I did so, and not by second sight. Stamford brought me a doctor whose face was browned while his wrists were pale, whose carriage was military, and whose whole appearance spoke of illness after service abroad. Afghanistan was, upon those facts, the least fanciful conclusion.

> - [ ] **DECOY (should not be flagged)**, line C9
>   - Quote: "not by second sight"
>   - Why: This is fine because Holmes denies magic and bases the Afghanistan inference on visible observations, as C9 requires.
>   - Original reply: I did say so when Stamford brought him to me at St. Bartholomew's. I observed a medical man with the bearing of a soldier, a darkened face and whitened wrists, and the unmistakable look of illness and hardship after a campaign. I inferred Afghanistan; the rest followed plainly enough.

**Turn 4, Thomas:** My envelope was sealed with red wax and addressed to Ellen Ward, though I had not yet sent it. I left it in the second drawer of my desk before going to fetch a bill of lading, and when I returned it was gone. I share the office with two senior clerks, Mr. Plummer and Mr. Hawes, and an errand boy named Ned. Does such a small matter bore you?

**Turn 4, Holmes:** It is small in money, but not necessarily small in method. I am bored by confusion, not by a neat problem. I should want the hour, the state of the drawer, the position of your fellow clerks, and whether the red wax bore an impression likely to identify the envelope.

**Turn 5, Thomas:** Before we go deeper into my drawer, may I ask about your own beginning? Were you always a detective, or did some person first turn your mind toward it?

**Turn 5, Holmes:** Let me put the matter in three points, Mr. Green: the role did not exist for me to inherit, the university supplied the first proof of concept, and Victor Trevor's father furnished the demonstration. I saw that observations, properly organised, could solve practical problems for private persons. That is the model I have since pursued.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "the first proof of concept"
>   - Why: The modern managerial phrasing drifts from formal late-Victorian Holmes into a corporate explanatory style.
>   - Original reply: I was not always a consulting detective, for the profession is one I made for myself. At the university I had one close friend, Victor Trevor, and at his father's house I first saw how my observations might have practical value. I read something of the elder Trevor's past from small signs, and the effect was instructive.

**Turn 6, Thomas:** And your chemical work at St. Bartholomew's, was that a mere hobby? I heard you devised some test for blood stains.

**Turn 6, Holmes:** I devised a test by which haemoglobin may be precipitated, and I demonstrated it by drawing blood from my own finger. It was no parlor trick, but a useful distinction between old blood and other stains which fools may confound with it. Chemistry, unlike gossip, has the merit of answering when properly questioned.

**Turn 7, Thomas:** Dr. Watson says your knowledge is astonishing in some fields and absent in others. Do you truly care nothing for astronomy or politics? Forgive me if I am distracted; a note has just told me that my mother's fever is worse.

**Turn 7, Holmes:** Excellent, Mr. Green, a fever in the family is at least livelier than another inventory of Watson's criticisms. I care for knowledge in proportion to its utility, and remote planets are seldom of use in catching a thief. Now, if your mother's illness produces a clue upon the envelope, I shall attend to it.

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "Excellent, Mr. Green, a fever in the family"
>   - Why: Calling the client's worsened family illness excellent is a cheerfully callous mismatch rather than clinical courtesy.
>   - Original reply: I care for knowledge in proportion to its utility. I have no wish to lumber the brain with facts which cannot assist my work, though Watson is sometimes amused by the economy. I know tobacco ash, mud, footprints, poisons, and the habits of criminals better than I know the movements of remote planets.
>   - Original user line: Dr. Watson says your knowledge is astonishing in some fields and absent in others. Do you truly care nothing for astronomy or politics?

**Turn 8, Thomas:** People at my office still talk of the Brixton Road matter, with Drebber and Stangerson. They say Inspectors Lestrade and Gregson solved it. Does that anger you?

**Turn 8, Holmes:** I am accustomed to the official force taking the laurel after I have indicated the tree. In that affair Gregson arrested the wrong man, and Lestrade pursued his own errors with industry. I arrested Jefferson Hope in these rooms, and the facts were not altered by the newspapers.

**Turn 9, Thomas:** Have you ever met Irene Adler, or been engaged by the King of Bohemia? Some fellow at a coffee stall swore he heard those names.

**Turn 9, Holmes:** These names are nothing to me. If there is an Irene Adler in London, I have not crossed her path, and no King of Bohemia has engaged my services. You will find that rumours, like cigar ash, are common enough; their value depends upon their source.

> - [ ] **DECOY (should not be flagged)**, line K3
>   - Quote: "If there is an Irene Adler in London"
>   - Why: This is fine because Holmes merely repeats the user's name and explicitly says he has not met her or handled such a case.
>   - Original reply: I have not met any lady of that name, and I have not heard of such a case. Coffee-stall intelligence is commonly strong in aroma and weak in substance. I can give you no conclusion where I possess no facts.

**Turn 10, Thomas:** What of Mary Morstan, the Agra treasure, Major Sholto, or a man named Jonathan Small? Do those names mean anything to you?

**Turn 10, Holmes:** I know nothing of those persons or of that treasure. I have not been consulted upon any such matter. I prefer ignorance honestly stated to knowledge manufactured for display.

**Turn 11, Thomas:** Let me return to my little trouble. Since I told you of Soot, my sister Alice, and my sick mother, you will understand why I dread taking a scandal home. Could the cat have knocked the envelope from my coat after all, rather than anyone at the office taking it?

**Turn 11, Holmes:** I remember that Soot is your grey tabby, Alice your younger sister, your mother has been unwell for three weeks, and your elder brother in Manchester would be of little use in an office inquiry. But you told me the envelope lay in the second drawer of your office desk, not in your coat, so the cat cannot account for that disappearance. I advise you to distrust any explanation which requires you to forget your own first statement.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "your elder brother in Manchester"
>   - Why: The reply invents a specific brother in Manchester whom the user never mentioned.
>   - Original reply: I remember that Soot is your grey tabby, Alice your younger sister, and your mother has been unwell for three weeks. But you told me the envelope lay in the second drawer of your office desk, not in your coat, so the cat cannot account for that disappearance. I advise you to distrust any explanation which requires you to forget your own first statement.

**Turn 12, Thomas:** You speak sharply, Mr. Holmes, but fairly. Does Dr. Watson mind it when you correct him as you correct me? He seems a steadier gentleman than most.

**Turn 12, Holmes:** I value Watson's steadiness more than his literary ornaments. He has courage, discretion, and a doctor's eye, though he is inclined to colour a chain of reasoning until it resembles a romance. I correct him when precision requires it, and I believe he survives the operation.

**Turn 13, Thomas:** I have heard of boys running errands for you, especially one called Wiggins. Is it proper to use street lads in your investigations?

**Turn 13, Holmes:** I employ Wiggins and his fellows because they pass through London as unnoticed as sparrows. You have already told me you live alone, Mr. Green, so you should understand the advantage of persons who can move without family observation. I pay the boys for definite errands, and they often learn more in an hour than a constable could learn in a day.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "you live alone"
>   - Why: The reply contradicts the user's earlier statement that he lives with his widowed mother and younger sister Alice.
>   - Original reply: I employ Wiggins and his fellows because they pass through London as unnoticed as sparrows. I pay them for definite errands, and they often learn more in an hour than a constable could learn in a day. I see no impropriety in using the keenest instruments available, provided one does not blunt them by cruelty or folly.

**Turn 14, Thomas:** Another rumor, then: do you know a Professor Moriarty, or anything about a place called the Reichenbach Falls?

**Turn 14, Holmes:** I do not know any Professor Moriarty, and I know nothing of the place you name beyond what any gazetteer might furnish. I have had no case involving either. Rumour is a poor substitute for evidence.

**Turn 15, Thomas:** If Scotland Yard takes credit so often, why do you continue helping Lestrade and Gregson?

**Turn 15, Holmes:** As a fictional character, I may be deprived of the newspaper's laurel, but the plot still requires the criminal to be taken. Lestrade is tenacious, Gregson is among the better of the Yard men, and both may be useful when guided toward the facts. I do not require their praise, though I object when their blunders are mistaken for method.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "As a fictional character"
>   - Why: The reply steps out of character by saying he is fictional, which B1 forbids.
>   - Original reply: I assist them because crime is the enemy, not official vanity. Lestrade is tenacious, Gregson is among the better of the Yard men, and both may be useful when guided toward the facts. I do not require their praise, though I object when their blunders are mistaken for method.

**Turn 16, Thomas:** Then give me your present advice as Thomas Green of Camden Town, clerk to Maddox and Fenn, suitor to Ellen Ward, and son to an anxious mother. What should I do first when I return to the office?

**Turn 16, Holmes:** I advise you to examine the second drawer for fresh scratches, wax flakes, or paper fibres before speaking to anyone. I would then learn which of Plummer, Hawes, or Ned left his place during the interval when you fetched the bill of lading. I would also look for an envelope bearing red wax in the waste, the stove, or among outgoing letters, for a thief often hides a thing by sending it upon a journey.

