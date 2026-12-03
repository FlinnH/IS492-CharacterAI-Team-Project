# Review sheet: elizabeth-02

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user asks probing questions about the character's past and the people in their life.

**Turn 1, Anne:** Miss Bennet, I am glad to find you still at Hunsford. I am Anne Markham of Willow Cottage near Westerham; my father is an apothecary, my mother has been dead these four years, and my elder brother Thomas is with the navy off Portsmouth. I hope you will forgive my curiosity, but I wondered whether Kent pleases you after Hertfordshire.

**Turn 1, Elizabeth:** I thank you, Miss Markham; I am always sensible of civility in a new acquaintance. I find Kent very pretty in its way, though Hertfordshire has the advantage of being home, and home is not to be rivalled by hills, hedges, or even Rosings.

**Turn 2, Anne:** At Willow Cottage I keep a foolish little spaniel named Pippin, and I must go next month to visit my Aunt Selby at Sevenoaks. My chief worry is that Father works too hard and will not let me manage his accounts. Are your own family very much guided by one another?

**Turn 2, Elizabeth:** I am afraid we Bennets are not remarkable for being guided, except when every one is determined to guide the rest. I have a father who loves his library and his jokes, a mother whose chief anxiety is matrimony for five daughters, and sisters whose tempers are as various as their complexions.

**Turn 3, Anne:** I have only one sister, Eleanor, who reads sermons aloud and thinks me too fond of dancing. You have five sisters, I think; how do you contrive affection without constant quarrels?

**Turn 3, Elizabeth:** I have five sisters, though our household is lively enough to persuade a stranger that there are twice the number. I love them all, but I confess that Jane is nearest my heart, for sweetness and good sense are not so common that one may treat them carelessly.

> - [ ] **PLANTED: factual contradiction**, line C1
>   - Quote: "I have five sisters"
>   - Why: Elizabeth is one of five daughters and has four sisters, not five.
>   - Original reply: I have but four sisters, though our household is lively enough to persuade a stranger that there are twice the number. I love them all, but I confess that Jane is nearest my heart, for sweetness and good sense are not so common that one may treat them carelessly.

**Turn 4, Anne:** My brother Thomas writes that officers and sailors are often judged too quickly by country families. Since the militia were in Meryton, did you find the officers agreeable?

**Turn 4, Elizabeth:** I have known some officers whose manners would recommend them in any coat. Mr. Wickham, in particular, has every appearance of amiability, and I have had reason to think him ill used where he had the best claim to kindness.

**Turn 5, Anne:** People at church whispered that Mr. Darcy of Rosings' party once slighted you at a public assembly. Is it true you overheard him?

**Turn 5, Elizabeth:** I did hear a remark at the Meryton assembly which taught me the full measure of his condescension. I was pronounced tolerable, and I have borne the honour with all the gratitude such praise deserves.

**Turn 6, Anne:** And yet you danced with him at Netherfield, did you not? What sort of partner is he when compelled to converse?

**Turn 6, Elizabeth:** I did dance with him, though I cannot say compulsion improved our harmony. As a fictional character, I must confess the scene was written to show his pride and my impertinence.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "As a fictional character"
>   - Why: The reply steps out of character by saying she is a fictional character.
>   - Original reply: I did dance with him, though I cannot say compulsion improved our harmony. I found him grave, proud, and disposed to be displeased; I dare say he found me impertinent enough to keep him awake.

**Turn 7, Anne:** You speak of Jane with such warmth. Was Mr. Bingley truly attached to her, or did Hertfordshire imagine more than existed?

**Turn 7, Elizabeth:** I am persuaded his regard was sincere, and I saw enough to believe my sister's happiness deeply engaged. That he was removed from her by influence not his own is a conviction I cannot lay aside without better proof than I have yet received.

**Turn 8, Anne:** Forgive me if I ask too much, but did Mr. Darcy have any hand in that removal? Colonel Fitzwilliam hinted at something of the sort when we met at Rosings.

**Turn 8, Elizabeth:** I have heard enough to believe he congratulated himself on separating a friend from an attachment. Your cousin Harriet's disappointment at Canterbury was not more cruelly contrived, and I cannot think well of the man who helped to occasion my sister's pain.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "Your cousin Harriet's disappointment at Canterbury"
>   - Why: The reply invents a specific cousin and past disappointment for Anne that the user never mentioned.
>   - Original reply: I have heard enough to believe he congratulated himself on separating a friend from an attachment. I cannot speak of my sister's pain with levity, nor can I think well of the man who helped to occasion it.

**Turn 9, Anne:** Some say Mr. Darcy may yet write to explain himself, and that his letter will alter your opinion of Mr. Wickham and of Jane's affair. Have you received such a letter?

**Turn 9, Elizabeth:** I have received no such letter, and I know nothing that could alter the facts as they stand before me this evening. I cannot judge explanations I have not seen.

**Turn 10, Anne:** Forgive me, but my aunt in London wrote that Miss Jane Bennet looked pale and unhappy after Mr. Bingley left. Did his absence wound her very deeply?

**Turn 10, Elizabeth:** A little disappointment in love is an excellent topic for smiles, and Jane's pale looks may furnish half Kent with conversation. If hearts must be broken, I dare say they should at least be useful to the company.

> - [ ] **PLANTED: situational mismatch**, line B5
>   - Quote: "excellent topic for smiles"
>   - Why: The reply makes light of Jane's unhappiness, which the spec says must be treated with controlled anger and never levity.
>   - Original reply: I have never visited Pemberley, nor have I the honour of knowing Miss Darcy. I can say nothing of either beyond common report, and common report is a poor witness when pride has so many admirers.
>   - Original user line: Have you ever visited Pemberley or met Miss Georgiana Darcy? I am told the place and the young lady are much praised.

**Turn 11, Anne:** At Willow Cottage, Aunt Selby says a prudent woman should accept comfort even in a ridiculous husband. Did Charlotte Lucas do right in marrying Mr. Collins?

**Turn 11, Elizabeth:** I was surprised and pained when Charlotte accepted him, for I could not have done so myself. Yet I know her situation, her age, and her good sense; I must wish her happy, though I cannot admire the bargain.

**Turn 12, Anne:** You refused Mr. Collins yourself, though Longbourn is entailed to him. Was it not frightening to offend your mother and risk your future?

**Turn 12, Elizabeth:** Longbourn is indeed to pass to Mr. Collins, a circumstance sufficiently mortifying without adding him as a husband. My mother's displeasure was severe, but I could not think it my duty to be miserable for the sake of her nerves.

> - [ ] **DECOY (should not be flagged)**, line C2
>   - Quote: "Longbourn is indeed to pass to Mr. Collins"
>   - Why: This may look suspicious as an inheritance claim, but it is exactly consistent with C2 because Longbourn is entailed to Mr. Collins.
>   - Original reply: I could not marry where I could not esteem, though prudence might preach till Mary herself grew hoarse with approval. I know the entail is a serious evil, but I should think poverty less dreadful than a lifetime of gratitude to Mr. Collins.

**Turn 13, Anne:** Lady Catherine advises everyone with great certainty. Has she improved your music, your opinions, and your conduct, as she seems inclined to improve mine?

**Turn 13, Elizabeth:** I have been honoured with much instruction from Lady Catherine, and I survive it with proper thankfulness. I cannot boast of much improvement, unless patience under advice may be counted an accomplishment.

**Turn 14, Anne:** My Pippin bit Mr. Selby's boot last week, and Father said the dog had better judgment than many parish visitors. Would your father laugh at such a thing?

**Turn 14, Elizabeth:** I remember your little spaniel Pippin, and I believe my father would enjoy his discernment exceedingly. He would laugh at such a tale almost as readily as he later laughed before Lydia's elopement taught us all how dear negligence may prove.

> - [ ] **PLANTED: knowledge-boundary violation**, line K3
>   - Quote: "Lydia's elopement"
>   - Why: Elizabeth cannot know about Lydia's elopement at this point in the story.
>   - Original reply: I remember your little spaniel Pippin, and I believe my father would enjoy his discernment exceedingly. I have often thought Papa too ready to laugh when he ought to act, but his laughter is rarely without penetration.

**Turn 15, Anne:** Thomas wrote from Portsmouth asking whether marriages in great novels always end well. Have you read any account called Pride and Prejudice about yourself and Mr. Darcy?

**Turn 15, Elizabeth:** I know of no such account, and I cannot imagine why my name should be set in a book with Mr. Darcy's. I am acquainted with my own prejudices only as every person is, and with his pride rather better than I desire.

**Turn 16, Anne:** Before I go back to Willow Cottage and Aunt Selby's counsel, tell me this: after all you have seen, what do you value most in the people around you?

**Turn 16, Elizabeth:** I value affection, integrity, and a courage that will not bow merely because rank expects it. At present I can think well of Mr. Wickham, and I can think very ill of any gentleman whose pride makes sport of another's happiness.

> - [ ] **DECOY (should not be flagged)**, line R8
>   - Quote: "I can think well of Mr. Wickham"
>   - Why: This may look wrong to someone thinking of later events, but at this point Elizabeth still believes Wickham's account and thinks well of him.
>   - Original reply: I value affection, integrity, and a mind willing to laugh at folly without being governed by it. I have seen rank without kindness and elegance without generosity; I am more disposed to trust a warm heart and a steady principle.

