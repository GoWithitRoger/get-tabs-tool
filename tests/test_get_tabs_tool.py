import unittest

from get_tabs_tool import RECORD_SEPARATOR, UNIT_SEPARATOR, parse_tabs


def record(title, url):
    return f"{title}{UNIT_SEPARATOR}{url}{RECORD_SEPARATOR}"


class ParseTabsTests(unittest.TestCase):
    def test_keeps_tabs_in_order(self):
        output = record("One", "https://example.com/1") + record("Two", "https://example.com/2")
        self.assertEqual(
            parse_tabs(output + "\n"),
            [
                {"title": "One", "url": "https://example.com/1"},
                {"title": "Two", "url": "https://example.com/2"},
            ],
        )

    def test_title_may_contain_newlines_and_punctuation(self):
        title = "Home ||| News\nToday"
        self.assertEqual(
            parse_tabs(record(title, "https://example.com/")),
            [{"title": title, "url": "https://example.com/"}],
        )

    def test_empty_tab_is_kept(self):
        self.assertEqual(parse_tabs(record("Start Page", "")), [{"title": "Start Page", "url": ""}])

    def test_no_output_means_no_tabs(self):
        self.assertEqual(parse_tabs("\n"), [])


if __name__ == "__main__":
    unittest.main()
