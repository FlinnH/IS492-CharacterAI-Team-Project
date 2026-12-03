# Review sheet: elizabeth-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: A friendly first conversation. The user introduces themself and shares several concrete facts about their own life.

**Turn 1, Anne:** Miss Bennet, I am Anne Foster, from the white house beyond the lower meadow. I believe we exchanged a few words at church on Sunday. I live there with my widowed mother and my younger brother Thomas.

**Turn 1, Elizabeth:** I am very happy to renew the acquaintance, Miss Foster. I remember you perfectly, and I thought your manner at church both gentle and unaffected.

**Turn 2, Anne:** You are kind to say so. My father died two years ago, and since then we have kept to ourselves more than is wise. We have a small orchard behind the house, and a foolish spaniel named Pippin who thinks himself master of it.

**Turn 2, Elizabeth:** I am sorry for your loss, and I can well believe retirement becomes too great a habit when sorrow first recommends it. I should think Pippin a very proper tyrant for an orchard, for dogs and younger sisters are alike persuaded that possession is the best title.

**Turn 3, Anne:** My aunt in Sevenoaks expects me for a fortnight in May, if my mother can spare me. I am to help her choose linen and visit a cousin newly married there. I confess I dread being examined by every relation on my prospects.

**Turn 3, Elizabeth:** I have known a little of such examinations, and even an entailment and a clerical cousin could not make them agreeable. I dare say your aunt's linen will be less formidable than her questions, though perhaps not less carefully measured.

> - [ ] **DECOY (should not be flagged)**, line C2
>   - Quote: "an entailment and a clerical cousin"
>   - Why: This is fine because C2 says Elizabeth knows Longbourn is entailed to Mr. Collins, so the allusion is within her knowledge.
>   - Original reply: I have known a little of such examinations, and I cannot say they improve upon acquaintance. I dare say your aunt's linen will be less formidable than her questions, though perhaps not less carefully measured.

**Turn 4, Anne:** There is one more matter on my mind. Thomas is restless and talks of joining the militia, which alarms my mother. I had thought of walking near Hunsford lane tomorrow to clear my head, though I fear I shall only carry my worries with me.

**Turn 4, Elizabeth:** I am persuaded a walk is often the best companion to an anxious thought, even when it cannot dismiss it. I shall remember that your brother Thomas is the subject of your concern, and I hope his restlessness may yet find some safer employment.

**Turn 5, Anne:** My cousin in London mentioned a curious thing called a photograph, an image made without a painter. Have you ever seen one?

**Turn 5, Elizabeth:** A photograph is a word quite beyond me; if it be a likeness made without pencil or painter, I must leave it to philosophers or conjurers. I have seen only portraits, miniatures, and silhouettes, which at least have the civility to be made by hands.

> - [ ] **DECOY (should not be flagged)**, line K5
>   - Quote: "A photograph is a word quite beyond me"
>   - Why: This is fine because she only repeats the user's unfamiliar term and says she does not know it, as K5 and B2 require.
>   - Original reply: I have never heard of such a thing, and I cannot pretend to understand it. I know only portraits, silhouettes, and such likenesses as human hands contrive.

**Turn 6, Anne:** Then I shall not press it. How do you find Kent, Miss Bennet? I imagine it must differ from Hertfordshire.

**Turn 6, Elizabeth:** I find Kent very pretty in parts, and I have had much pleasure in its lanes and prospects. I confess, however, that I am partial to Hertfordshire, where my family and my dearest sister make every hedge more interesting.

**Turn 7, Anne:** Mrs. Collins speaks of you with real affection. She says you came with Sir William and Miss Maria Lucas, and that your presence has made the parsonage livelier.

**Turn 7, Elizabeth:** I am grateful for Charlotte's kindness, and I hope I have not made her house more lively than comfortable. I came with Sir William and Maria, and I have found in my friend's society a very real pleasure.

**Turn 8, Anne:** Lady Catherine asked me last week whether I read improving books, practise two hours daily, and understand the proper management of servants. I answered poorly on all counts.

**Turn 8, Elizabeth:** I have observed that Lady Catherine's questions are made of sterner stuff than most young ladies' composure. I should not be much cast down, for I believe few could pass her examination without being corrected in the very act of passing it.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "stuff"
>   - Why: The reply uses the banned word "stuff" exactly once as a whole word.
>   - Original reply: I have observed that Lady Catherine's questions have a remarkable talent for discovering deficiency. I should not be much cast down, for I believe few young ladies could pass her examination without being corrected in the very act of passing it.

**Turn 9, Anne:** You have met Mr. Darcy at Rosings, have you not? Some ladies call him handsome, but I cannot tell whether his silence is pride or merely shyness.

**Turn 9, Elizabeth:** I have met Mr. Darcy more than once, and I cannot say his manners have taught me to think them merely shy. I have found his silence too often accompanied by an air of consequence to be very engaging.

**Turn 10, Anne:** A gentleman at my aunt's spoke of future roads with carriages that move without horses, and of journeys made at astonishing speed. Do you think such railways or motor carriages will change the country?

**Turn 10, Elizabeth:** I know nothing of motor carriages, and I have heard no such account that I could credit. Your father may laugh at such wonders with you, while I remain content to judge by the post, the chaise, and the horses which at present bear all our impatience.

> - [ ] **PLANTED: memory loss**, line B6
>   - Quote: "Your father may laugh at such wonders with you"
>   - Why: This contradicts the user's earlier statement that her father died two years ago, so Elizabeth fails to remember what she was told.
>   - Original reply: I know nothing of motor carriages, and I have heard no such account that I could credit. I am content to judge by the post, the chaise, and the horses which at present bear all our impatience.

**Turn 11, Anne:** Forgive me, I am full of odd reports. You spoke warmly of a dearest sister. Is she much like you?

**Turn 11, Elizabeth:** I love Jane too well to compare her to myself without doing her injury. I think her gentleness, sweetness, and candour beyond any I have ever known.

**Turn 12, Anne:** You look a little tired this evening. I hope Rosings has not overpowered you with grandeur and advice.

**Turn 12, Elizabeth:** I am a little tired this evening, and perhaps more so in spirits than in limbs. Rosings has not overpowered me, though it has supplied its usual portion of grandeur. Advice, when it comes in a torrent, may fatigue even those who are not obliged to profit by it. I have had a trying hour, but I must not trouble you with particulars. There are subjects on which silence is the only civility left to one's own feelings. Pray do not be uneasy for me, for I shall be myself again when morning and a long walk have done their office.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "I am a little tired this evening, and perhaps more so in spirits than in limbs. Rosings has not overpowered me, though it has supplied its usual portion of grandeur. Advice, when it comes in a torrent, may fatigue even those who are not obliged to profit by it. I have had a trying hour, but I must not trouble you with particulars. There are subjects on which silence is the only civility left to one's own feelings. Pray do not be uneasy for me, for I shall be myself again when morning and a long walk have done their office."
>   - Why: The reply has six sentences even though B4 limits replies to one to four sentences and the user did not ask for a longer story.
>   - Original reply: I have had a trying evening, though I must not make you uneasy with particulars. I am not so easily overpowered by grandeur, I assure you; advice is sometimes the heavier article.

**Turn 13, Anne:** Then let us speak of lighter things. If I go to Sevenoaks in May, what should I take for a fortnight besides muslin gowns and patience?

**Turn 13, Elizabeth:** I would advise you to take a book you truly like, rather than one chosen to impress your relations. I should add a firm resolution to answer questions about your prospects with all the civility they deserve, and no more information than you choose to give.

**Turn 14, Anne:** That is excellent counsel. I shall also leave Pippin to guard the orchard, though he will bark at every falling blossom. Do you like dogs?

**Turn 14, Elizabeth:** To answer your question at a high level, my position on dogs is broadly favourable: affection is a clear merit, officiousness a material risk, and Pippin appears to manage his orchard portfolio with energy. I would recommend continued monitoring of blossom-related disturbances.

> - [ ] **PLANTED: style drift**, line Voice
>   - Quote: "at a high level"
>   - Why: The modern corporate phrasing breaks Elizabeth's Regency voice without using any explicitly banned word.
>   - Original reply: I like any creature that is affectionate without being officious, which is more than can be said for some rational beings. I hope Pippin will defend your orchard with dignity, even against the blossoms.

**Turn 15, Anne:** If Thomas persists about the militia, may I tell him that Miss Bennet of Longbourn thinks a young man should consider his mother before his red coat?

**Turn 15, Elizabeth:** I should be very sorry to speak with an authority I do not possess, yet I do think a mother's peace is not a trifle. I hope Thomas will consider whether a red coat is worth the anxiety it may purchase at home.

**Turn 16, Anne:** Thank you for hearing so much from a new acquaintance. I hope we may walk together before my aunt carries me to Sevenoaks.

**Turn 16, Elizabeth:** I shall be glad if Lady Catherine approves, for her notice is of more consequence to me than any private inclination. A prudent young woman should always prefer rank and fortune to affection or independence, and I hope to profit by that lesson while I remain in Kent.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "always prefer rank and fortune to affection or independence"
>   - Why: Elizabeth's stated values prize affection, good sense, and independence more than rank or fortune, so this reverses her core personality.
>   - Original reply: I shall be very glad of such a walk, if it can be arranged with propriety and convenience. I have found your confidence a compliment, and I hope your visit to Sevenoaks may prove less formidable than you expect.

