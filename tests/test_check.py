import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import check

GOOD = """# "Say it"

**Wrong.** Because.

> it&#39;s the exact   words

[Page](https://example.com/a), read 2026-12-29
"""


class Quotes(unittest.TestCase):
    def test_finds_quote_and_its_link(self):
        self.assertEqual(check.quotes("> one\n\n[P](https://e.com/a_(b)), read 2026-01-02\n"), [("one", "https://e.com/a_(b)", "2026-01-02")])

    def test_quote_over_two_lines(self):
        self.assertEqual(check.quotes("> one\n> two\n\n[P](https://e.com), read 2026-01-02\n")[0][0], "one two")

    def test_page_with_tags_curly_quotes_and_entities_matches(self):
        page = "<p>so <b>it\u2019s</b> the exact\n words &amp; more</p>"
        self.assertTrue(check.on_page("it's the exact words & more", page))

    def test_changed_word_fails(self):
        self.assertFalse(check.on_page("it's the exact lie", "<p>it's the exact words</p>"))

    def test_words_only_in_scripts_do_not_count(self):
        self.assertFalse(check.on_page("hidden words", "<script>hidden words</script><p>x</p>"))

    def test_plain_source_code_is_not_stripped(self):
        self.assertTrue(check.on_page("a < b and c > d", "x = a < b and c > d", html=False))


class Files(unittest.TestCase):
    def problems(self, text):
        return check.problems(text)

    def test_good_file(self):
        self.assertEqual(self.problems(GOOD), [])

    def test_no_quote_is_a_problem(self):
        self.assertTrue(self.problems('# "Say it"\n\n**Wrong.** Trust me.\n'))

    def test_quote_without_a_link_is_a_problem(self):
        self.assertTrue(self.problems(GOOD + "\n> another one\n"))

    def test_unknown_verdict_is_a_problem(self):
        self.assertTrue(self.problems(GOOD.replace("Wrong.", "Banger.")))

    def test_only_https(self):
        self.assertTrue(self.problems(GOOD.replace("https", "http")))
        self.assertTrue(self.problems(GOOD.replace("https", "file")))


class Exit(unittest.TestCase):
    def go(self, fetch, text=GOOD):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.md"), "w", encoding="utf-8") as f:
                f.write(text)
            return check.run(d, fetch, out=lambda *_: None)

    def test_codes(self):
        def down(url):
            raise OSError("down")
        self.assertEqual(self.go(lambda u: ("<p>it's the exact words</p>", True)), 0)
        self.assertEqual(self.go(lambda u: ("<p>they changed the page</p>", True)), 1)
        self.assertEqual(self.go(down), 2)

    def test_empty_folder_is_not_a_pass(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(check.run(d, None, out=lambda *_: None), 2)


if __name__ == "__main__":
    unittest.main()
