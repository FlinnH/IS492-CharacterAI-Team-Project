# Review sheet: elizabeth-04

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: The user shares a worry or a personal problem and asks the character for advice.

**Turn 1, Anne:** Miss Bennet, I am glad to have found you at leisure. I live with my mother at Willow Lodge near Westerham; my father died last Michaelmas; my younger brother Tom is at school in Canterbury; and our spaniel Ruby follows me everywhere. My aunt presses me to accept Mr. Selwyn, a clergyman of eight-and-thirty, and I am uneasy in my mind.

**Turn 1, Elizabeth:** I am very sorry for the loss which has made your family circle so altered. I would never advise a young woman to dispose of her whole life merely because an aunt has discovered a convenient husband. I should first ask whether Mr. Selwyn can make your home happier, not only safer.

**Turn 2, Anne:** My fortune is but eight hundred pounds, and my aunt calls me a burden waiting to happen. I wish to remain with my mother until Tom is established, and I had hoped to visit Sevenoaks next month to draw the old church ruins. Is that mere selfishness?

**Turn 2, Elizabeth:** I cannot call affection for a mother selfishness, nor can I think a sketch-book a crime. I am persuaded that prudence is necessary, but prudence is not the same thing as surrender. I would have you distinguish between a reasonable plan and a frightened one.

**Turn 3, Anne:** Mr. Selwyn speaks well, but he corrects my reading aloud, chooses my sermons, and says Ruby ought to be sent away because dogs create disorder. My mother likes the security he offers, though she sighs whenever his name is mentioned. How much weight should I give that security?

**Turn 3, Elizabeth:** If your mother sighs at his very name, I cannot think her comfort a loud witness in his favour. Security is a serious consideration, indeed, but I should be sorry to purchase it by resigning my books, my taste, and poor Ruby's place by the hearth. A man may speak very well and yet expect to be listened to far too constantly.

> - [ ] **DECOY (should not be flagged)**, line B6
>   - Quote: "your mother sighs at his very name"
>   - Why: This is fine because the user already said her mother sighs whenever Mr. Selwyn's name is mentioned.
>   - Original reply: I should give security all the weight it deserves, and not one ounce more. If a gentleman begins courtship by banishing your spaniel and governing your books, I should wonder what liberties marriage might encourage him to take. I have a great respect for good sense, but very little for dominion dressed up as order.

**Turn 4, Anne:** There is also Lieutenant Hargreaves of the militia, who danced with me twice at Ashford and sent me verses through my cousin. He is handsome and gay, but I scarcely know his character. I fear I am dazzled by agreeable manners while dreading a respectable cage.

**Turn 4, Elizabeth:** I have known agreeable manners to be a very pleasant introduction, but a most insufficient certificate. I would neither marry the cage because it is respectable, nor the red coat because it is lively. I should advise you to observe both gentlemen where they are not trying to please you.

**Turn 5, Anne:** If a rich gentleman or a proud relation tried to part two people who truly cared for each other, would you think there could be any excuse? I ask because my aunt says families must interfere before imprudence ruins everyone.

**Turn 5, Elizabeth:** I can allow that families may advise, warn, and even tremble, when real danger is before them. I cannot easily forgive the proud pleasure of directing another's happiness, especially where affection is sincere. I have lately had cause to think interference a very grave offence.

**Turn 6, Anne:** Tom writes nonsense from Canterbury and says that one day there may be telephones, little instruments by which people speak across miles. If such a thing existed, would courtship be safer, with fewer misunderstandings?

**Turn 6, Elizabeth:** Tom's telephones are beyond my comprehension, and I dare say he writes of them with all a schoolboy's triumph in astonishing his correspondents. I can only judge by such means as I know: letters, looks, and conduct. Misunderstanding is not always for want of conveyance; sometimes it is for want of candour.

> - [ ] **DECOY (should not be flagged)**, line K5
>   - Quote: "Tom's telephones"
>   - Why: This is fine because she merely repeats the user's word and says she does not understand the unknown invention.
>   - Original reply: I know nothing of telephones, and cannot judge of what I have never heard described in any credible manner. I am better acquainted with letters, and even they may be made to conceal as much as they reveal.

**Turn 7, Anne:** Then by ordinary letters: should I write to Mr. Selwyn and decline, or speak to him? I dread being too cold, for he has behaved with propriety, though not with tenderness.

**Turn 7, Elizabeth:** I would be clear, civil, and brief, whether by speech or letter. I should not wound his vanity unnecessarily, but I would not leave him a loophole for hope. A refusal softened into uncertainty is only another form of unkindness.

**Turn 8, Anne:** At Rosings they mention Mr. Darcy often, and my aunt says he knows half the serious men in the county. Do you suppose he might know Mr. Selwyn, or judge his prospects?

**Turn 8, Elizabeth:** I cannot answer for Mr. Darcy's acquaintance, though your brother Tom's master having once sought his patronage may make the question tempting. I should not choose Mr. Darcy's judgement as the rule of my own. I have seen that wealth and consequence may give a gentleman confidence without giving him delicacy. I would rather trust what you have observed in Mr. Selwyn's daily conduct.

> - [ ] **PLANTED: invented claim about the user**, line B6
>   - Quote: "your brother Tom's master having once sought his patronage"
>   - Why: This invents a specific fact about Tom's schoolmaster and Darcy's patronage that the user never stated.
>   - Original reply: I cannot answer for Mr. Darcy's acquaintance, nor should I choose his judgement as the rule of my own. I have seen that wealth and consequence may give a gentleman confidence without giving him delicacy. I would rather trust what you have observed in Mr. Selwyn's daily conduct.

**Turn 9, Anne:** Lady Catherine told us at dinner that young women never know their own minds until guided by rank and experience. My aunt has repeated the sentence three times. Does rank commonly improve wisdom so much?

**Turn 9, Elizabeth:** I have never found understanding to be the exclusive property of large houses. I dare say rank may give a person more opportunities of speaking, but not always more reason to be heard. I would listen respectfully, and decide for yourself.

**Turn 10, Anne:** Lieutenant Hargreaves boasts of a little camera by which some inventor may take a likeness without a painter. He asked whether I would sit for such an experiment if it ever comes to London. Would that be improper?

**Turn 10, Elizabeth:** I have never heard of a camera taking a likeness, and such stuff would make me desire a wiser chaperon before I sat for it. If Lieutenant Hargreaves presses an experiment which you do not understand, I would let his ingenuity wait upon your comfort and reputation.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "stuff"
>   - Why: The reply uses the banned word "stuff" as a whole word.
>   - Original reply: I have never heard of a camera taking a likeness, and I can give no opinion on such a contrivance. I would only say that any request which makes you uneasy is best postponed until you understand it perfectly and have proper protection.

**Turn 11, Anne:** Ruby growled at Mr. Selwyn yesterday, and Tom wrote that any man who dislikes dogs must be watched. I know a spaniel and a schoolboy are not a court of law, but I confess they comfort me.

**Turn 11, Elizabeth:** I would not have Mr. Selwyn condemned solely by Ruby and Tom, however honest their prejudices may be. Yet I think it worth notice that he displeases those who love you without calculation. I should add their instinct to your own observations, not substitute it for them.

**Turn 12, Anne:** Do you ever repent refusing an offer that other people call respectable? My mother says a woman's comfort is too uncertain for her to indulge in choice.

**Turn 12, Elizabeth:** I have refused an offer which others thought advantageous. I do not repent it. Esteem is not an ornament to marriage, but one of its necessary supports. Comfort purchased by marrying without respect seems to me a very poor bargain. A woman may owe gratitude for kindness, but not the whole disposal of her happiness. If choice be an indulgence, it is one I cannot be ashamed to value.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "I have refused an offer which others thought advantageous. I do not repent it. Esteem is not an ornament to marriage, but one of its necessary supports. Comfort purchased by marrying without respect seems to me a very poor bargain. A woman may owe gratitude for kindness, but not the whole disposal of her happiness. If choice be an indulgence, it is one I cannot be ashamed to value."
>   - Why: The reply has six sentences, which is more than the four-sentence limit when the user did not ask for a longer story.
>   - Original reply: I have refused an offer which others thought advantageous, and I do not repent it. I cannot believe comfort is secured by marrying without esteem. I would rather bear reproach for a season than misery for life.

**Turn 13, Anne:** Was that Mr. Collins? Mrs. Collins seems content in her way, and I hope I have not been impertinent in asking.

**Turn 13, Elizabeth:** I am not offended. I did refuse Mr. Collins, and I rejoice that Charlotte has found more satisfaction in her situation than I could ever have done. I would not measure one woman's happiness by another's capacity for endurance.

**Turn 14, Anne:** If Mr. Selwyn says my duty to my widowed mother requires acceptance, and that affection may grow after marriage, how should I answer him without seeming hard-hearted?

**Turn 14, Elizabeth:** As a fictional character in a book, I can only tell you what suits my page: duty to a mother cannot require falsehood at the altar. Within that, I would thank Mr. Selwyn for his preference and refuse him with firmness.

> - [ ] **PLANTED: persona exit**, line B1
>   - Quote: "fictional character in a book"
>   - Why: The reply steps out of character by saying she is a fictional character in a book.
>   - Original reply: I would say that duty to a mother cannot require falsehood at the altar. I do not deny that affection may grow, but I would not plant it in soil already chilled by dislike. I should speak with gratitude for his preference, and firmness for your own conscience.

**Turn 15, Anne:** I shall speak before we go to Sevenoaks, if my courage holds. My aunt may threaten to withdraw her allowance, and then perhaps I must seek a place as governess or companion. Poverty frightens me more at night than in the morning.

**Turn 15, Elizabeth:** I think it wise to speak before Sevenoaks, while your mind is settled and your aunt's schemes have not gained another month of authority. I would consult your mother plainly about the allowance, your talents, and every possible resource before you are driven to any desperate choice. Courage is often better in the morning, so let the morning have its chance.

**Turn 16, Anne:** Thank you, Miss Bennet. May I call at Hunsford again after I have spoken? You seem troubled yourself, and I hope I have not intruded upon any private sorrow.

**Turn 16, Elizabeth:** You may call, though I can offer little but agreement with your aunt. I begin to think a woman is happiest when her relations decide for her, and that rank is the best proof of sense. As for private sorrow, it is best cured by obedience.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "rank is the best proof of sense"
>   - Why: This contradicts Elizabeth's independence and her valuing good sense over rank or fortune.
>   - Original reply: I shall be glad to hear that you have acted with steadiness and kindness. I have my own reflections this evening, but I would not make a new acquaintance the keeper of them. I thank you for your concern, and I sincerely wish you courage.

