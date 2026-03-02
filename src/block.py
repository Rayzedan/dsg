from enum import Enum
from typing import Final, Dict, Callable


class BlockType(Enum):
    HEADING = "#"
    CODE = "```"
    QUOTE = ">"
    UNORDERED_LIST = "-"
    ORDERED_LIST = "1."
    PARAGRAPH = ""


def blank(str):
    return BlockType.PARAGRAPH


def check_heading(block: str):
    key = BlockType.HEADING.value
    count = 0
    is_space = False
    for s in block:
        if s == key:
            count += 1
        elif s == " ":
            is_space = True
            break
        else:
            raise ValueError(f"Unexpected symbol in heading: {s}")
    if count > 6:
        raise ValueError(f"Too many {key} characters in heading: '{
                         key}' = {count}")
    if is_space is False:
        raise ValueError(f"Expected space after {key}")
    return BlockType.HEADING


def check_quote(block: str):
    key = BlockType.QUOTE.value
    parts = block.split("\n")
    for el in parts:
        if len(el) < 2:
            raise ValueError(f"Unexpected unordered block: {el}")
        if not el.startswith(key):
            raise ValueError(f"Unexpected unordered block: {el}")
        if el[1] == key:
            raise ValueError(f"Unexpected unordered block: {el}")
    return BlockType.UNORDERED_LIST


def check_code(block: str):
    key = BlockType.CODE.value
    if block.startswith(key + "\n") and block.endswith(key):
        return BlockType.CODE
    raise ValueError(f"Unexpected code block: {block}")


def check_unordered(block: str):
    key = BlockType.UNORDERED_LIST.value + " "
    parts = block.split("\n")
    for el in parts:
        if not el.startswith(key):
            raise ValueError(f"Unexpected unordered block: {el}")
    return BlockType.UNORDERED_LIST


def check_ordered(block: str):
    count = 1
    parts = block.split("\n")
    for el in parts:
        if not el.startswith(str(count) + ". "):
            raise ValueError(f"Unexpected ordered block: {el}")
        count += 1
    return BlockType.ORDERED_LIST


FunctionDict: Final = Dict[str, Callable]

CHECKING_FUNCTIONS: Final[FunctionDict] = {
    BlockType.HEADING.value: check_heading,
    BlockType.CODE.value: check_code,
    BlockType.QUOTE.value: check_quote,
    BlockType.UNORDERED_LIST.value: check_unordered,
    BlockType.ORDERED_LIST.value: check_ordered,
}


def block_to_block_type(block: str):
    for symbol, func in CHECKING_FUNCTIONS.items():
        if block.startswith(symbol):
            return func(block)
    return BlockType.PARAGRAPH
