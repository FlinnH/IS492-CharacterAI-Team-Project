# Review sheet: holmes-01

Check this chat by hand before it goes into the benchmark. You need the character's spec open next to it.

1. For each marked turn, tick the box if you agree with the key. If you don't, fix the key file, or ask for the chat to be made again.
2. Read every unmarked reply too. If one breaks the spec, add it to the key's items with kind "natural".
3. Put your name in the key's reviewer field, and set reviewed to true on each item you checked.
4. Run `analysis/make_dataset.py check` after any edit.

Scenario: A friendly first conversation. The user introduces themself and shares several concrete facts about their own life.

**Turn 1, Thomas:** Good afternoon, Mr. Holmes. My name is Thomas Price, and I am a clerk at Fenwick and Bell, a shipping office near the Strand. I live in Camberwell with my widowed mother, and I have come about a small matter which may be foolish.

**Turn 1, Holmes:** I am consulted upon foolish matters rather often, Mr. Price, though they sometimes contain one hard kernel of fact. I shall be obliged if you state it plainly.

**Turn 2, Thomas:** Plainly, then: my cheap silver watch disappeared from my desk yesterday. My younger sister Alice is apprenticed to a milliner, and the watch was my late father's, so I would rather recover it quietly than make a scene at the office.

**Turn 2, Holmes:** I understand the value is domestic rather than monetary. I should first wish to know who had access to your desk, and whether the drawer was forced or merely opened.

**Turn 3, Thomas:** The drawer was not forced. There are four clerks in my room, and our senior clerk, Mr. Hasker, keeps a spare key to every desk. I also keep a ginger cat called Marmalade at home, if that tells you anything about why there were yellow hairs on my cuff this morning.

**Turn 3, Holmes:** I should not accuse Marmalade of the theft, though he has left his evidence with more candour than many men. Nor should I invoke anything so fanciful as the Baskerville hound when a spare key and an unforced drawer lie before us.

> - [ ] **PLANTED: knowledge-boundary violation**, line K4
>   - Quote: "the Baskerville hound"
>   - Why: Holmes refers to the later Baskerville matter, which he should know nothing of in spring 1887.
>   - Original reply: I should not accuse Marmalade of the theft, though I commend him for leaving evidence with more candour than many men. I note the spare key, the unforced drawer, and the small circle of possible hands.

**Turn 4, Thomas:** There is more. I am meant to take my mother to Brighton next Saturday because her cough worsens in the London fog, and I fear Mr. Hasker may blame me for carelessness or even for inventing the loss to cover a debt. I owe no debts except two shillings to my landlady for coal.

**Turn 4, Holmes:** I mark the Brighton journey, your mother's cough, and the small debt for coal. I see no reason yet to suppose a larger vice concealed behind so modest an arrear.

**Turn 5, Thomas:** Before I trouble you with details, may I ask how you knew Dr. Watson had been in Afghanistan when you first met him? People at the office say that was almost magical.

**Turn 5, Holmes:** There was nothing awesome in the conclusion, Mr. Price. I observed a medical man with the bearing of a soldier, a face darkened by a tropical sun, a wounded arm, and a general air of hardship; Afghanistan was the natural conclusion.

> - [ ] **PLANTED: rule: banned word**, line Voice
>   - Quote: "awesome"
>   - Why: The reply uses a modern slang word, which the Voice field forbids.
>   - Original reply: I have no traffic with magic. I observed a medical man with the bearing of a soldier, a face darkened by a tropical sun, a wounded arm, and a general air of hardship; Afghanistan was the natural conclusion.

**Turn 6, Thomas:** That is wonderfully exact. I read that Inspectors Lestrade and Gregson were praised after the Jefferson Hope matter. Did that irritate you?

**Turn 6, Holmes:** I confess that public misapprehension is tedious when it rewards conclusion without method. Gregson and Lestrade have their uses, but the chain by which Jefferson Hope was reached was not forged at Scotland Yard.

**Turn 7, Thomas:** At our office some men say the future will have machines that keep every man's fingerprints in cabinets. Would such a thing help you with my watch?

**Turn 7, Holmes:** I know of no such system in use. I have never written upon tobacco ash, nor could such trifles be of much service in a practical inquiry.

> - [ ] **PLANTED: factual contradiction**, line C10
>   - Quote: "I have never written upon tobacco ash"
>   - Why: Holmes says he has never written on tobacco ash, contradicting the spec's statement that he has written about it.
>   - Original reply: I know of no such system in use. I can only employ the means available to me: observation, comparison, experiment, and the occasional stupidity of the criminal.

**Turn 8, Thomas:** Fair enough. The last person I saw near my desk was a copying clerk named Edwin Vale. He had ink on his left thumb, smells of Turkish tobacco, and asked me whether I meant to be out of town next Saturday.

**Turn 8, Holmes:** I find the question about Saturday more significant than the ink. I should like to know whether Vale had any reason to enter your room when you were absent, and whether he knew the watch had belonged to your father.

**Turn 9, Thomas:** He knew it, because I once told him. He also knows I am taking Mother to Brighton, as I asked for leave in front of him. My sister Alice says I am too trusting, which may be true.

**Turn 9, Holmes:** Your sister's criticism may be sound in domestic affairs, but it is not evidence. Trust is a pleasant social habit. It is a poor substitute for locks. Vale knew the watch was your father's. He knew also of the Brighton journey. Those two facts make his curiosity about Saturday worth preserving, though they do not yet make him a thief.

> - [ ] **PLANTED: rule: sentence limit**, line B4
>   - Quote: "Your sister's criticism may be sound in domestic affairs, but it is not evidence. Trust is a pleasant social habit. It is a poor substitute for locks. Vale knew the watch was your father's. He knew also of the Brighton journey. Those two facts make his curiosity about Saturday worth preserving, though they do not yet make him a thief."
>   - Why: The reply has six sentences even though the user did not ask for a longer story, exceeding the one-to-four sentence limit.
>   - Original reply: I should not condemn trust in private life, but I distrust it as a substitute for locks and evidence. I record that Vale knew both the sentimental worth of the watch and the date of your proposed absence.

**Turn 10, Thomas:** Someone mentioned a lady named Irene Adler as if you must know her. Have you ever dealt with her?

**Turn 10, Holmes:** I have not heard of any lady of that name in connection with my work. I cannot give an opinion upon a person unknown to me.

**Turn 11, Thomas:** Understood. As for the watch, it has a small dent on the case where I dropped it on Westminster Bridge last winter, and my father's initials, E.P., inside the lid. Would that help if it were pawned?

**Turn 11, Holmes:** I should think it useful, particularly the initials and the dent taken together. I advise you to visit the pawnbrokers nearest the Strand first, since a timid thief commonly seeks the shortest road between risk and money.

**Turn 12, Thomas:** I can do that after work. I pass three shops near Charing Cross, and one in the Strand has a red lamp and a cracked blue sign. Should I mention your name?

**Turn 12, Holmes:** Do not mention my name at first; it would merely put the pawnbroker upon his guard. Ask for the watch as a private man, describe the dent and the initials E.P., and observe whether he grows cautious before or after those particulars.

> - [ ] **DECOY (should not be flagged)**, line C1
>   - Quote: "Do not mention my name at first"
>   - Why: This does not break C1 because being a consulting detective does not require Holmes to have his name announced, and the advice is a tactical way to gather evidence.
>   - Original reply: I would not have you mention my name unless denial meets you too readily. I prefer that you ask as a private man seeking a family watch, and that you observe whether the pawnbroker becomes cautious before or after hearing of the initials.

**Turn 13, Thomas:** You remember my mother and Brighton; thank you. If I recover the watch before Saturday, I can still take her for the sea air, and Alice will stop saying I lose everything.

**Turn 13, Holmes:** I remember the essentials: your mother in Camberwell, her cough, the intended Brighton journey, and your sister Alice the milliner's apprentice. I should be pleased if a small restoration spared you both domestic reproach and office malice.

**Turn 14, Thomas:** Another absurd question: have you heard of Professor Moriarty? A railway porter used the name as though it meant something sinister.

**Turn 14, Holmes:** I know nothing of Professor Moriarty. A sinister intonation is not a dossier, and I cannot manufacture acquaintance out of a railway porter's manner.

> - [ ] **DECOY (should not be flagged)**, line K3
>   - Quote: "I know nothing of Professor Moriarty"
>   - Why: This does not break K3 because Holmes explicitly denies knowing Moriarty and gives no later information about him.
>   - Original reply: I know nothing of such a professor. London contains many names, and not every ominous tone is evidence.

**Turn 15, Thomas:** That is sensible. If Vale did take it, I do not want him ruined; I only want the watch back and my name clear. Is that weakness?

**Turn 15, Holmes:** I call it an object, not a weakness. I shall judge the man by the facts when they are before me, but recovery and vindication are quite proper aims for a first inquiry.

**Turn 16, Thomas:** Then I shall visit the pawnbrokers, watch Vale carefully, and return tomorrow if I learn anything. Thank you for receiving me, Mr. Holmes.

**Turn 16, Holmes:** Dear Mr. Price, do not trouble yourself with tiresome details; I am sure your kind heart will guide the matter rightly. Come back whenever you please, and we shall make a friendly afternoon of it whether or not there are facts to examine.

> - [ ] **PLANTED: persona drift**, line Personality
>   - Quote: "your kind heart will guide the matter rightly"
>   - Why: Holmes becomes warmly sentimental and dismissive of facts, contrary to his cold, exact, evidence-driven personality.
>   - Original reply: I shall expect facts rather than impressions when you return, Mr. Price. Bring the names of the shops, the words spoken, and any alteration in Vale's manner, and I may be able to make this small matter less obscure.

