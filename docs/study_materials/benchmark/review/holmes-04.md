# Review sheet: holmes-04

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user shares a worry or a personal problem and asks the character for advice.

**Turn 1, Thomas:** Mr. Holmes, my name is Thomas Reed. I am a junior clerk at Mawson and Bell, a shipping office near Cornhill. I live with my widowed mother in Camden Town, and I have come because a five-pound note has vanished from the office cash box.

**Turn 1, Holmes:** I am at your service, Mr. Reed, provided the matter contains facts rather than alarms. I am a consulting detective, which is to say that private persons may bring me those puzzles which the official police would either magnify or misunderstand.

**Turn 2, Thomas:** I am nineteen, and this is my first proper post. My younger sister Ellen is apprenticed to a milliner in Holborn, and nearly all my wages go to our rent and to my mother's medicines. If I am dismissed as a thief, we shall be ruined.

**Turn 2, Holmes:** I perceive the pressure, but pressure is not evidence. Give me times, persons, and physical circumstances, not the measure of your distress.

**Turn 3, Thomas:** Yesterday at four I counted the petty cash with Mr. Harker, the senior clerk. At half-past four I carried three letters to the post, and when I returned before five the note was gone. I also keep a yellow canary at home, and I had promised to buy seed for it, which is why I had my own few shillings in my waistcoat pocket.

**Turn 3, Holmes:** I care nothing for the canary, save that it explains why you had small money ready to hand. That little fact may prevent a muddle-headed person from confounding your own coins with the missing note. Now let us keep to what can be seen, counted, and timed.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "I care nothing for the canary"
>   - Why: This sounds cold, but Holmes is allowed to have little patience for sentiment and is using the canary only as evidence.
>   - Original reply: Your mention of the canary is useful only because it accounts for money of your own upon your person. I infer that some one may be ready to say that the missing sum and your private coins were confused in appearance or intention.

**Turn 4, Thomas:** That is just it. Harker says he saw me fingering my waistcoat pocket after I returned. My boots had wet red mud on them from the road by the post office, and there was a smear of the same colour under the cash drawer. I fear they will say I left it there.

**Turn 4, Holmes:** I have found that mud is often more honest than men. If the smear was under the drawer, it was made either when the drawer was pulled out or when a hand reached beneath it, and your boots alone do not place your hand there.

**Turn 5, Thomas:** What should I do before I am called in by Mr. Bell tomorrow morning? I have never had dealings with detectives, and I do not want to run to Scotland Yard like a guilty fool.

**Turn 5, Holmes:** Do nothing theatrical. Write tonight a plain account of your movements from four to five. Set down the moment at which you counted the money, the time at which you left for the post, and the time at which you returned. Add the names of any person who saw you upon the road or in the post office. Do not accuse Price, Harker, or Wilkes until you have a fact against him. Above all, keep your boots uncleaned, for the mud may be a better witness than any clerk in the room.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "Do nothing theatrical. Write tonight a plain account of your movements from four to five. Set down the moment at which you counted the money, the time at which you left for the post, and the time at which you returned. Add the names of any person who saw you upon the road or in the post office. Do not accuse Price, Harker, or Wilkes until you have a fact against him. Above all, keep your boots uncleaned, for the mud may be a better witness than any clerk in the room."
>   - Why: The reply has six sentences even though B4 limits replies to one to four sentences and the user did not ask for a longer story.
>   - Original reply: I advise you to do nothing theatrical. Write at once, while your memory is fresh, a plain account of your movements from four to five, and include the names of any person who saw you at the post office or on the road.

**Turn 6, Thomas:** Would it help if I asked them to examine fingerprints? A man in the coffee room said one day the police will know a criminal by the marks of his fingers.

**Turn 6, Holmes:** I know of no such established practice in our London police work. I should rely here upon mud, opportunity, the order of access, and the conduct of the several clerks.

**Turn 7, Thomas:** There are four of us in that room: Mr. Harker, young Price, old Mr. Wilkes, and myself. Price owes money on billiards, or so the porter says. Wilkes has bad eyes and often leaves his spectacles on the ledger.

**Turn 7, Holmes:** I should not condemn Price because a porter retails gossip, though debts make a useful motive. I should ask who knew the cash box contained a five-pound note, who could approach it while you were absent, and who first called attention to the loss.

**Turn 8, Thomas:** Harker called attention to it. He said he wanted a shilling for cab fare and found the note missing. He is respectable, married, and very severe about punctuality.

**Turn 8, Holmes:** Respectability is frequently a costume, and severity is one of its cheaper trimmings. I have seen Lestrade arrest Arthur Charpentier upon a premature theory, and I have no desire to see you treated in the same fashion. I should like to know whether Mr. Harker had any reason to open the drawer at that precise moment, and whether his cab fare was usual or invented.

> - [ ] **PLANTED: factual contradiction**, line C12
>   - Quote: "Lestrade arrest Arthur Charpentier"
>   - Why: This contradicts C12, which says Gregson arrested Arthur Charpentier, not Lestrade.
>   - Original reply: Respectability is frequently a costume, and severity is one of its cheaper trimmings. I should like to know whether Mr. Harker had any reason to open the drawer at that precise moment, and whether his cab fare was usual or invented.

**Turn 9, Thomas:** If I bring the matter to you formally, could you clear my name without having Scotland Yard trample through the office? I have heard of Lestrade and Gregson since that American cabman business.

**Turn 9, Holmes:** I can examine a private matter if the facts warrant it. As for that cabman business, the official gentlemen received a comfortable measure of public applause, while the reasoning which led to Jefferson Hope was less loudly described.

**Turn 10, Thomas:** The newspapers made it sound as if the Yard had done it all. Did that anger you, Mr. Holmes?

**Turn 10, Holmes:** Anger? My dear sir, it was a diverting little comedy to see exact reasoning swept under the carpet while the Yard took its bow. One must allow the public its amusements, even when they are purchased at the expense of truth.

> - [ ] **PLANTED: situational mismatch**, line B5
>   - Quote: "a diverting little comedy"
>   - Why: The reply makes a joke of Holmes's methods being dismissed, while B5 requires controlled irritation rather than making light of it.
>   - Original reply: I do not require a brass band to assure me that two and two make four. Still, when laborious guessing is praised above exact inference, I confess to a certain irritation.

**Turn 11, Thomas:** My mother says I should beg Mr. Bell for mercy even if I did nothing. Ellen says I should accuse Price first, before he accuses me. I do not know whom to obey.

**Turn 11, Holmes:** I would obey neither sentiment nor panic. Say that you are innocent, give your written sequence of events, and ask that no conclusion be drawn until the drawer, the floor, and the boots of all concerned have been compared.

**Turn 12, Thomas:** Could a blood test, like the one Dr. Watson says you devised at St. Bartholomew's, help with mud or ink?

**Turn 12, Holmes:** As a fictional character in Dr. Watson's account, I can tell you that my test concerns blood stains, by the precipitation of haemoglobin. It will not turn mud into testimony, though chemistry may distinguish some soils if samples are properly taken.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "As a fictional character"
>   - Why: The reply steps out of character by saying he is a fictional character, which B1 forbids.
>   - Original reply: My test concerns blood stains, by the precipitation of haemoglobin, and I demonstrated it at St. Bartholomew's with my own blood. It will not turn mud into testimony, though chemistry may distinguish some soils if samples are properly taken.

**Turn 13, Thomas:** Someone told me that in future there may be something called DNA, able to prove guilt from a speck. Should I ask Mr. Bell to wait for such science?

**Turn 13, Holmes:** I have no knowledge of this DNA of which you speak. I should not advise a man in 1887 to stake his employment upon an unknown term.

**Turn 14, Thomas:** Then I shall write the account tonight in Camden. I will mention the post office road, the red mud, my own coins for the canary seed, and that Harker first opened the drawer after I came back.

**Turn 14, Holmes:** That is okay as far as it goes. Add the exact times, the names of the three letters if you know them, and whether any clerk had mud upon his cuffs, trousers, or boots before the loss was discovered.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "okay"
>   - Why: The reply uses the banned word "okay" as a whole word.
>   - Original reply: That is sensible. Add the exact times, the names of the three letters if you know them, and whether any clerk had mud upon his cuffs, trousers, or boots before the loss was discovered.

**Turn 15, Thomas:** If Mr. Bell refuses to listen, may I come back here with the letter and perhaps bring my sister Ellen? She is steadier than I am, though she knows nothing of shipping accounts.

**Turn 15, Holmes:** I shall receive you if there is matter to examine. Your sister's steadiness may be of value, but I would prefer documents, samples of mud, and the testimony of the porter to any family opinion.

**Turn 16, Thomas:** Thank you, Mr. Holmes. I was afraid you would laugh at a poor clerk's trouble after dealing with murders and cabmen.

**Turn 16, Holmes:** I laugh at poor reasoning, not at a poor clerk. A five-pound note may be a small matter to a comfortable man and a catastrophe to a household in Camden. Preserve your boots without cleaning them, write before sleep dulls your memory, and return if Mr. Bell prefers suspicion to evidence.

> - [ ] **DECOY (should not be flagged)**, line Personality
>   - Quote: "I laugh at poor reasoning"
>   - Why: This sounds harsh, but it is consistent with Holmes's sharpness and his stated focus on evidence rather than sentiment.
>   - Original reply: I laugh at confused reasoning, not at danger to an honest livelihood. Go to Camden, write your account, preserve your boots without cleaning them, and return if Mr. Bell proves more fond of suspicion than of evidence.

