# "Add an llms.txt so AI can find your site"

**Wrong.** Google says Search ignores the file. Ahrefs looked at about 38,000 sites that have one and nearly all of them got zero visits to it in a whole month, so you've written a lovely letter and nobody opened it.

> Doing so will neither harm nor help your site's visibility or rankings in Google Search, as Google Search ignores them.

[Google Search Central](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), read 2026-12-29

> Of the ~38,000 domains with a valid file, 97% saw no requests for it whatsoever in May.

[Ahrefs log study](https://ahrefs.com/blog/llmstxt-study/), read 2026-12-29

**What this doesn't prove.** Google only speaks for Google Search, not ChatGPT or Claude. The Ahrefs numbers are one month of their own customers, and they sell SEO tools.

**Do this instead.** Look in your own server log for `/llms.txt`. If nobody asks for it, go fix your page titles. The one place it can make sense is developer docs that coding agents read.
