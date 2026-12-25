import tempfile
import unittest
from pathlib import Path

import publish as p


class Publishing(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.site, self.live = root / "site", root / "live"
        self.site.mkdir()
        self.live.mkdir()
        self.write("index.html", "<a href='about.html'>About</a>")
        self.write("about.html", "<h1>About</h1>")

    def tearDown(self):
        self.temp.cleanup()

    def write(self, name, text):
        (self.site / name).write_text(text)

    def current(self):
        return p.read_pointer(self.live)["release"]

    def test_staging_changes_nothing_for_visitors(self):
        p.stage(self.site, self.live)
        self.assertIsNone(self.current())

    def test_same_files_give_the_same_release(self):
        self.assertEqual(p.stage(self.site, self.live), p.stage(self.site, self.live))

    def test_go_live_and_back(self):
        first = p.stage(self.site, self.live)
        p.go(self.live, first)
        self.write("about.html", "<h1>About us</h1>")
        second = p.stage(self.site, self.live)
        p.go(self.live, second)
        self.assertEqual(self.current(), second)
        self.assertEqual(p.back(self.live), first)
        self.assertEqual(self.current(), first)

    def test_broken_link_is_refused(self):
        self.write("index.html", "<a href='prices.html'>Prices</a>")
        with self.assertRaisesRegex(p.PublishError, "prices.html, which is not there"):
            p.stage(self.site, self.live)

    def test_outside_links_and_anchors_are_fine(self):
        self.write("index.html", "<a href='https://example.com'>x</a><a href='#top'>y</a><a href='mailto:a@b.c'>z</a>")
        self.assertEqual(p.check(self.site), [])

    def test_a_token_in_the_page_is_refused(self):
        self.write("app.js", "const t = 'EAA" + "x" * 40 + "'")
        with self.assertRaisesRegex(p.PublishError, "key or token"):
            p.stage(self.site, self.live)

    def test_a_stale_release_cannot_overwrite_newer_work(self):
        mine = p.stage(self.site, self.live)
        self.write("about.html", "<h1>Theirs</h1>")
        theirs = p.stage(self.site, self.live)
        p.go(self.live, theirs)
        with self.assertRaisesRegex(p.PublishError, "Someone published after you staged"):
            p.go(self.live, mine)
        self.assertEqual(self.current(), theirs)

    def test_damaged_release_brings_the_old_one_back(self):
        first = p.stage(self.site, self.live)
        p.go(self.live, first)
        self.write("about.html", "<h1>New</h1>")
        second = p.stage(self.site, self.live)
        (self.live / "releases" / second / "about.html").write_text("cut sho")
        with self.assertRaisesRegex(p.PublishError, "previous release is back"):
            p.go(self.live, second)
        self.assertEqual(self.current(), first)


if __name__ == "__main__":
    unittest.main()
