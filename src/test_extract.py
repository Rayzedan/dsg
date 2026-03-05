import unittest

from extract import extract_markdown_images, extract_markdown_links, extract_title


class TestExtract(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        text = "This is text with a link [to boot dev](https://www.boot.dev)\
                and [to youtube](https://www.youtube.com/@bootdotdev)"
        matches = extract_markdown_links(text)
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev")
            ], matches)

    def test_extract_title_basic(self):
        self.assertEqual("Hello", extract_title("# Hello"))

    def test_extract_title_strips_whitespace(self):
        self.assertEqual("Hello", extract_title("#   Hello  "))

    def test_extract_title_missing(self):
        with self.assertRaises(ValueError):
            extract_title("## Not a title")


if __name__ == "__main__":
    unittest.main()
