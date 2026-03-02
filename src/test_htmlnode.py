import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    def test_eq(self):
        node = HTMLNode(props={"href": "test", "target": "_blank"})
        self.assertEqual(node.props_to_html(), "href=\"test\" target=\"_blank\"")


if __name__ == "__main__":
    unittest.main()
