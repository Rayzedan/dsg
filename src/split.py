from textnode import TextNode, TextType
from extract import extract_markdown_links, extract_markdown_images
from typing import List
from copy import copy


def split_nodes_delimiter(old_nodes: List[TextNode], delimiter: str, text_type: TextType) -> List[TextNode]:
    new_nodes: List[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        if delimiter not in node.text:
            new_nodes.append(node)
            continue

        parts = node.text.split(delimiter)

        if len(parts) % 2 == 0:
            raise ValueError(f"Invalid markdown: unmatched delimiter {
                             delimiter} in: {node.text}")

        for i, part in enumerate(parts):
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))

    return new_nodes


def split_nodes_image(old_nodes: List[TextNode]) -> List[TextNode]:
    new_nodes: List[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        images = extract_markdown_images(node.text)

        if not images:
            new_nodes.append(node)
            continue

        remaining_text = node.text

        for alt_text, url in images:
            image_pattern = f"![{alt_text}]({url})"

            parts = remaining_text.split(image_pattern, maxsplit=1)

            if parts[0] and not parts[0].isspace():
                new_nodes.append(
                    TextNode(text=parts[0], text_type=TextType.TEXT))

            new_nodes.append(
                TextNode(text=alt_text, text_type=TextType.IMAGE, url=url))

            if len(parts) > 1:
                remaining_text = parts[1]
            else:
                remaining_text = ""

        if remaining_text and not remaining_text.isspace():
            new_nodes.append(
                TextNode(text=remaining_text, text_type=TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes: List[TextNode]) -> List[TextNode]:
    new_nodes: List[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        images = extract_markdown_links(node.text)

        if not images:
            new_nodes.append(node)
            continue

        remaining_text = node.text

        for alt_text, url in images:
            image_pattern = f"[{alt_text}]({url})"

            parts = remaining_text.split(image_pattern, maxsplit=1)

            new_nodes.append(
                TextNode(text=parts[0], text_type=TextType.TEXT))

            new_nodes.append(
                TextNode(text=alt_text, text_type=TextType.LINK, url=url))

            if len(parts) > 1:
                remaining_text = parts[1]
            else:
                remaining_text = ""

        if remaining_text:
            new_nodes.append(
                TextNode(text=remaining_text, text_type=TextType.TEXT))

    return new_nodes
