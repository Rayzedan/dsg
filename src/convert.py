from split import split_nodes_delimiter, split_nodes_link, split_nodes_image
from block import block_to_block_type, BlockType
from textnode import TextType, TextNode
from leafnode import LeafNode
from parentnode import ParentNode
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
    children: List = []
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        block_type = block_to_block_type(block)
        children.append(block_to_html_node(block, block_type))
    return ParentNode("div", children)


def text_to_children(text: str) -> List[LeafNode]:
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(node) for node in text_nodes]


def block_to_html_node(block: str, block_type):
    if block_type == BlockType.HEADING:
        level = block.find(" ")
        text = block[level + 1:]
        return ParentNode(f"h{level}", text_to_children(text))
    if block_type == BlockType.CODE:
        content = block[len(BlockType.CODE.value):-len(BlockType.CODE.value)]
        if content.startswith("\n"):
            content = content[1:]
        code_node = text_node_to_html_node(TextNode(content, TextType.CODE))
        return ParentNode("pre", [code_node])
    if block_type == BlockType.QUOTE:
        lines = block.split("\n")
        cleaned = [line[1:].lstrip() if line.startswith(">") else line for line in lines]
        text = " ".join(cleaned)
        return ParentNode("blockquote", text_to_children(text))
    if block_type == BlockType.UNORDERED_LIST:
        items = []
        for line in block.split("\n"):
            text = line[2:]
            items.append(ParentNode("li", text_to_children(text)))
        return ParentNode("ul", items)
    if block_type == BlockType.ORDERED_LIST:
        items = []
        for line in block.split("\n"):
            _, text = line.split(". ", 1)
            items.append(ParentNode("li", text_to_children(text)))
        return ParentNode("ol", items)
    text = " ".join(block.split("\n"))
    return ParentNode("p", text_to_children(text))
