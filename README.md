# says-who

Everyone online is very sure about everything. I go and find who actually said it.

One popular claim per page. What's true, the exact words from the source, the link, what the source doesn't prove, and what I'd do instead.

| People say | So is it? |
|---|---|
| [Add an llms.txt so AI can find your site](claims/llms-txt.md) | Wrong. 97% of them got zero visits in a month |
| [It has an em dash, so AI wrote it](claims/em-dash.md) | Wrong. The study that counted them says you can't do that |
| [Add statistics and AI search will pick you](claims/add-statistics.md) | Half true. The test let the model make the numbers up |
| [One reply is worth 27 likes on X](claims/x-reply-points.md) | Wrong. X's own code says it doesn't count like that |
| [You have to post on YouTube at the perfect time](claims/youtube-perfect-hour.md) | Half true. Helps early, YouTube says it's not known to matter later |

## Don't believe me either

```
git clone https://github.com/A1VARA5/says-who
cd says-who
python scripts/check.py
```

It opens every source and looks for the exact quote. If a page changed or I copied it wrong, it says MISSING. It already caught me once, I'd linked one page and quoted another.

It only proves the words are there. Whether I understood them is on me, so read the page.

## Does the skill help?

I asked Claude Sonnet the same four questions six times, three with the skill and three without, all my own settings off. It got the answers broadly right both ways, so no, it doesn't turn a stupid AI into a clever one. With the skill it took about 12 seconds instead of about 42 and quoted Google, X and YouTube directly. Without it, it searched the web and mostly linked marketing blogs talking about them. It also found a review I'd missed for one of the claims, so I added that.

Six runs is a look, not a study.

## Use it as a skill

For Claude Code. It checks this list before it repeats internet wisdom at you, and it has to say how strong the proof is.

```
git clone https://github.com/A1VARA5/says-who ~/.claude/skills/says-who
```

Run `git pull` in there now and then, I keep adding.

## Rules I keep

- No quote, no claim. I open the page and copy the words, a search summary doesn't count.
- Every page says what it doesn't prove. If it's one company talking about itself, I say that.
- If I was wrong I change it and the history shows it.
- "Nobody knows" is a real answer.

## Got one that annoys you?

Open an issue with the claim and where you saw it. Or tell me I'm wrong, but bring a link.

## Credits

Made by MANIFESTA: [@MAN1FE5TA on X](https://x.com/MAN1FE5TA), [@a1vara5 on Telegram](https://t.me/a1vara5). I also try AI skills before you install them at [Tested Skills](https://t.me/testedskills).

The words are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), so copy them anywhere as long as you credit "MANIFESTA, @MAN1FE5TA" with a link. The code is MIT. The quotes belong to the people who wrote them.

Not advice for your business and not connected to any company named here. Pages change, so look at the date on each one.
