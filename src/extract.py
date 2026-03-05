import re


def extract_markdown_images(text: str):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_markdown_links(text: str):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)


def extract_title(markdown: str):
    for line in markdown.splitlines():
        match = re.match(r"^#(?!#)\s*(.*)$", line)
        if match:
            return match.group(1).strip()
    raise ValueError("No h1 header found")
