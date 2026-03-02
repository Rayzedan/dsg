from split import split_nodes_delimiter, split_nodes_link, split_nodes_image
from block import block_to_block_type
from textnode import TextType, TextNode
from htmlnode import HTMLNode
from leafnode import LeafNode
from typing import List


def text_node_to_html_node(text_node: TextNode):
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(tag=None, value=text_node.text)
        case TextType.BOLD:
            return LeafNode(tag="b", value=text_node.text)
        case TextType.ITALIC:
            return LeafNode(tag="i", value=text_node.text)
        case TextType.CODE:
            return LeafNode(tag="code", value=text_node.text)
        case TextType.LINK:
            return LeafNode(tag="a", value=text_node.text, props={"href": text_node.url})
        case TextType.IMAGE:
            return LeafNode(tag="img", value="", props={"src": text_node.url, "alt": text_node.text})
        case _:
            raise ValueError(f"Invalid text type: {text_node.text_type}")


def text_to_textnodes(text: str):
    temp = split_nodes_delimiter(
        [TextNode(text=text, text_type=TextType.TEXT)],
        "**",
        TextType.BOLD,
    )
    temp = split_nodes_delimiter(temp, "_", TextType.ITALIC)
    temp = split_nodes_delimiter(temp, "`", TextType.CODE)
    temp = split_nodes_image(temp)
    result = split_nodes_link(temp)
    return result


def markdown_to_blocks(markdown: str):
    parts = markdown.split("\n")
    result: List[str] = []
    temp = ""
    for el in parts:
        cleaned = el.strip()
        if cleaned:
            if temp:
                temp += ("\n")
            temp += cleaned
        elif temp:
            result.append(temp)
            temp = ""
    if temp:
        result.append(temp)
    return result


def markdown_to_html_node(markdown: str):
    node = HTMLNode()
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)

