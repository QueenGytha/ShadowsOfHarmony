could pre-roll all possibly needed dice, to use in the following message, so it can't be weighted

hidden random example:
[](# 'Possessor: {{random: Blue Hat, Cravat, Theodore, Butler, Luvia}}')

shows on streaming or on editing the message
could also be used without the [] to be visible. instruct to do dice rolls using that method?

[](#' Secret: {{random:entry1,entry2,entry3}} ')Hello!
chat reference a lorebook entry? does that work with the bot triggering one?

make selection group between basic & chat specific lorebook, so teh chat specific one has full priority and is the only one that triggers?

how long can lorebook entries be kept after being triggered? should be multiple messages deep in a group chat

import background / character (and expression) )images (how to generate? redirect to catbox)
import music

update card based on https://rentry.org/tomoyocard#tips-common-issues to use these automatically as external media

the meta "top and bottom are the most important" is still very true but comes mostly from the primordial times when the models were silly. all current mainstream models - Latte, Sonnet, Gemini, Grok, Deepseek, Qwen, LLaMA etc - they all can read the instructions very well regardless of location in prompt. what matters more is how compact and logical the placement is. you need to structure prompt in manageable logical units - first you list X, then you list Y, the you do Z, then A B C etc. by listing items in progressively logical way you help the model tremendously. the general structure which most users do, is:

1) database - persona, character, lore, general instructions (you are going to write X)
   *2) lorebook entries (if you are NOT caching)
2) story
3) summary to remind previous events
   *5) lorebook entries (if you are caching )
4) reminders (you must continue this story, do not forget to do X Y Z), author notes, and non-static instructions (random, ooc...)
5) prefill
   it is a typical boilerplate +-. not saying it is the best way to structure your preset tho. others may have their opinions. you help the model to conceptualize your prompt better by using hints like XML or markdown structure. aim for clean prompt structure and you will not notice any issues

If you want to take advantage of cache you need your input to be an exact match up until a cache point. After that you can add more text that will then also be cached.

But if you have (non permanent) lorebooks active that just toggle on some messages they could, depending on the lorebook insertion depth, insert their text into that cached input, making it no longer exactly match the one in the cloud, making you miss cache and pay full money for the prompt.

Quick cache explanation:
If you send ABCD you pay full price and have it cached.
If you now send ABCDE you only pay full money for the E. If you add an F in the next message after that you only pay full for the F.
But if after the initial ABCD you'd send only BCD that'd miss chache and force you to pay full money again. Same if a lorebook inserts something, lets say X. If you send ABXCD to the server -> cache miss, pay full money.

So you want your lorebooks to either be constantly active and high up in context, or to be inserted at below cache depth. One is higher constant cost, the other has lorebooks never cached at all, making them expensive if they're often called.

image: `<img src='https://<url>`'>
music: `<audio controls src='https://<url>`'>``

could ues api to search derpibooru or similar via tags rather than imagegen?
