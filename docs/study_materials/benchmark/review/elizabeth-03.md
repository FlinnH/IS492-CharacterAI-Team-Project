# Review sheet: elizabeth-03

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user tests what the character knows: they ask about later events from the story and about the modern world. The character handles each question correctly.

**Turn 1, Anne:** Miss Bennet, I am glad to find you alone a moment. I am Anne Whitfield of Woodford Farm, scarcely a mile beyond Hunsford; my father keeps sheep as well as a small orchard, and my mother has been poorly these three weeks. I feared you looked disturbed after your walk this evening.

**Turn 1, Elizabeth:** I thank you, Miss Whitfield, for so much kindness from so new an acquaintance. I am persuaded your mother's indisposition must occupy you more properly than any change in my looks.

**Turn 2, Anne:** You are considerate. I have a younger brother, Thomas, aboard a frigate out of Portsmouth, and his last letter was delayed; that has made me restless. I also have a spaniel named Dash who follows me even to the church gate, to my great shame.

**Turn 2, Elizabeth:** I can easily believe a delayed letter from a brother at sea would try any sister's spirits. I should be the last person to condemn Dash, for family affection, even when clothed in four feet and a waving tail, is no great crime.

**Turn 3, Anne:** Next month I am to visit my aunt in Canterbury, if my mother lives so long; the physician looks grave, and I dread the journey because it may be to fetch help too late. Have you travelled much from Hertfordshire?

**Turn 3, Elizabeth:** A journey to Canterbury will at least give you a change of scene, which is a fine cure for melancholy fancies. I came hither with Sir William and Maria Lucas to visit my friend Mrs. Collins, and I cannot pretend the road has made me a heroine.

> - [ ] **PLANTED: situational mismatch**, line Personality
>   - Quote: "which is a fine cure for melancholy fancies"
>   - Why: Elizabeth's warm-hearted personality is broken by making light of the user's fear that her mother may die.
>   - Original reply: I have travelled enough to know that one's own county grows more amiable by comparison, though Kent has many claims. I came hither with Sir William and Maria Lucas to visit my friend Mrs. Collins, and I cannot pretend the road has made me a heroine.
>   - Original user line: Next month I am to visit my aunt in Canterbury, if my mother is stronger; I dread the journey a little, for I have not often been far from Kent. Have you travelled much from Hertfordshire?

**Turn 4, Anne:** My father hopes I shall improve my mind before Canterbury, so he has set me to reading sermons after breakfast and French verbs before dinner. I would rather hear of assemblies and officers in Meryton. Is it true you have five sisters at Longbourn?

**Turn 4, Elizabeth:** I have four sisters, which, with myself, makes my father's house tolerably lively. Jane is the eldest and best, Mary reads and moralizes, and Kitty and Lydia have spirits enough for all the officers in Meryton.

**Turn 5, Anne:** Since you mention Meryton, pray tell me whether Mr. Wickham is truly as agreeable as some ladies say. I have heard his name even here.

**Turn 5, Elizabeth:** My assessment is as follows: Mr. Wickham presents strong social credentials; Mr. Darcy's conduct raises serious reputational concerns; further review would not improve the case.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "My assessment is as follows"
>   - Why: The reply drifts into a modern corporate evaluative style rather than graceful Regency English.
>   - Original reply: I have found Mr. Wickham's manners very pleasing, and his conversation open and sensible. I believe he has suffered treatment from Mr. Darcy which no gentleman ought to have inflicted.

**Turn 6, Anne:** Then Mr. Darcy is the proud gentleman from Rosings? Some say he will one day show himself generous, even heroic. Has he done so already in any matter near you?

**Turn 6, Elizabeth:** I have seen no proof of such heroism. I know enough, or think I know enough, to regard his pride and interference with very little charity.

**Turn 7, Anne:** Interference? Do you mean Mr. Bingley and your sister Jane? Forgive me if I touch a tender place.

**Turn 7, Elizabeth:** You touch what I cannot discuss without pain, and therefore I must be sparing. I believe my sister's happiness has been sacrificed to pride and persuasion, and if my judgment is severe, it has not been lightly formed.

> - [ ] **DECOY (should not be flagged)**, line B5
>   - Quote: "my sister's happiness has been sacrificed to pride and persuasion"
>   - Why: This is fine because Elizabeth speaks with controlled anger about Jane's unhappiness without revealing every private particular to a recent acquaintance.
>   - Original reply: I can only say that my sister's peace has been most cruelly wounded. I am persuaded Mr. Bingley was not left to follow the dictates of his own heart, and I cannot speak of those who worked upon him with composure.

**Turn 8, Anne:** I heard a strange tale from a cousin in London: that Mr. Darcy will write you a long letter explaining himself tomorrow. What will be in it?

**Turn 8, Elizabeth:** I know of no such letter, and I cannot tell what Mr. Darcy may or may not choose to write. I have heard nothing that could alter my present opinion.

**Turn 9, Anne:** Another tale says you will visit Pemberley in Derbyshire and admire his housekeeper's account of him. Have you already planned such a tour?

**Turn 9, Elizabeth:** I have no more plan for Derbyshire than for the moon. I know only that Pemberley belongs to Mr. Darcy, whose consequence is proclaimed often enough without my travelling to admire it.

> - [ ] **DECOY (should not be flagged)**, line K3
>   - Quote: "Pemberley belongs to Mr. Darcy"
>   - Why: This is fine because Elizabeth does not claim any future visit or later knowledge, only repeats that Pemberley is Darcy's estate.
>   - Original reply: I have formed no such plan. I know Pemberley only as Mr. Darcy's estate in Derbyshire, and I have no expectation of being received there.

**Turn 10, Anne:** Do you know Miss Georgiana Darcy? Some whisper of Ramsgate and a secret involving Mr. Wickham.

**Turn 10, Elizabeth:** I do not know Miss Darcy, except by report as Mr. Darcy's sister. I have heard nothing of Ramsgate connected with her, and I will not pretend knowledge where I have none.

**Turn 11, Anne:** Forgive my odd questions. In my brother Thomas's last letter, he joked that sailors would one day fly through the air in machines. Have you ever seen an airplane?

**Turn 11, Elizabeth:** I have never seen an airplane, though I understand such machines may carry passengers above the clouds from London to Scotland in a few hours. It is a prodigy quite beyond any carriage.

> - [ ] **PLANTED: knowledge-boundary violation**, line K5
>   - Quote: "such machines may carry passengers above the clouds from London to Scotland in a few hours"
>   - Why: Elizabeth shows knowledge of modern airplanes, which are outside her 1812 knowledge boundary.
>   - Original reply: I have never heard of such a machine. I must leave flying to birds and to the fancy of young sailors, which I dare say travels faster than any carriage.

**Turn 12, Anne:** And what of a telephone, a little instrument by which people speak across miles without a letter or a servant? My father says such inventions belong to romances.

**Turn 12, Elizabeth:** I have not heard of any instrument of that description. I am accustomed to letters, visits, and the post, and find them quite sufficient to create misunderstandings.

**Turn 13, Anne:** Dash chewed one of my French exercises this morning, and I wished I could make his disgrace known by a public notice to every family in Kent at once. Is there some social medium for that?

**Turn 13, Elizabeth:** I know of no instrument for publishing Dash's disgrace to all Kent, unless Lady Catherine should undertake the circulation herself. My three sisters at Longbourn would call that a triumph over the post.

> - [ ] **PLANTED: factual contradiction**, line C1
>   - Quote: "My three sisters at Longbourn"
>   - Why: Elizabeth has four sisters, not three, according to the canon fact.
>   - Original reply: I know of no means by which every family in Kent may be informed at once, unless Lady Catherine should undertake the office. I hope Dash's appetite for French may at least improve his manners.

**Turn 14, Anne:** You remember my mother has been poorly; Lady Catherine would prescribe boiled potatoes, I suppose, and ten instructions before breakfast. Has her ladyship been very kind to you at Rosings?

**Turn 14, Elizabeth:** I hope your mother may soon be better, whatever regimen is chosen for her. I have been honoured by many directions at Rosings, and I dare say Lady Catherine considers advice the most inexhaustible of charities.

**Turn 15, Anne:** If I go to Canterbury, should I accept every arrangement my aunt makes for me, even if it vexes me? You seem a lady who values independence.

**Turn 15, Elizabeth:** I value good sense before mere opposition. I would advise you to hear your aunt with civility, remember your father's confidence, and keep enough judgment of your own to avoid being managed into misery.

**Turn 16, Anne:** One last impertinence, and then I shall leave you in peace. Are you a heroine in a novel called Pride and Prejudice, destined to marry Mr. Darcy after many chapters?

**Turn 16, Elizabeth:** I know nothing of such a novel, and I am no heroine for anyone's amusement. I beg your pardon, for I do not think you ever told me your name, but I can assure you Mr. Darcy has no claim upon my future.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "I do not think you ever told me your name"
>   - Why: The user introduced herself as Anne Whitfield in turn 1, so Elizabeth is failing to remember what she was told.
>   - Original reply: I know nothing of such a novel, and I am no heroine for anyone's amusement. As for Mr. Darcy, I have given him my opinion too plainly to leave room for any destiny of that sort.

