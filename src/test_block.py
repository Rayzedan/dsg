import unittest
from block import BlockType, block_to_block_type


class TestBlock(unittest.TestCase):
    def test_correct_heading(self):
        self.assertEqual(block_to_block_type("# Heading"), BlockType.HEADING)

    def test_correct_heading_with_extra_headers(self):
        self.assertEqual(block_to_block_type(
            "#### Heading check"), BlockType.HEADING)

    def test_correct_heading_with_extra_headers_in_end(self):
        self.assertEqual(block_to_block_type(
            "# Heading check #"), BlockType.HEADING)

    def test_incorrect_heading_with_no_space(self):
        with self.assertRaises(ValueError):
            block_to_block_type("#Heading")

    def test_incorrect_heading_with_too_many_headers(self):
        with self.assertRaises(ValueError):
            block_to_block_type("#######Heading")

    def test_incorrect_heading_with_too_many_headers_and_space(self):
        with self.assertRaises(ValueError):
            block_to_block_type("####### Heading")

    def test_code_block(self):
        self.assertEqual(BlockType.CODE, block_to_block_type(
            "```\nstd::cout << \"Hello!\" << std::endl```"))

    def test_incorrect_code_block(self):
        with self.assertRaises(ValueError):
            self.assertEqual(BlockType.CODE, block_to_block_type(
                "````\nstd::cout << \"Hello!\" << std::endl```"))


if __name__ == "__main__":
    unittest.main()
