from os import listdir, mkdir, makedirs
from os.path import isfile, isdir, join, exists, dirname
from shutil import copy, rmtree

from convert import markdown_to_html_node
from extract import extract_title


def clean_dir(dir: str):
    if exists(dir):
        rmtree(dir)


def copy_all(path: str, dest: str):
    if not exists(dest):
        mkdir(dest)

    for p in listdir(path):
        src_path = join(path, p)
        dest_path = join(dest, p)

        if isdir(src_path):
            copy_all(src_path, dest_path)
        elif isfile(src_path):
            copy(src_path, dest_path)


def generate_page_all(path: str, template_path: str, dest: str, base_path: str):
    if not exists(dest):
        mkdir(dest)

    for p in listdir(path):
        src_path = join(path, p)
        dest_path = join(dest, p)

        if isdir(src_path):
            generate_page_all(src_path, template_path, dest_path, base_path)
        elif isfile(src_path):
            new_dest_path = dest_path.replace(".md", ".html")
            generate_page(src_path, template_path, new_dest_path, base_path)


def generate_page(from_path: str, template_path: str, dest_path: str, base_path: str):
    print(f"Generating page from {from_path} to {
          dest_path} using {template_path}")
    with open(from_path, "r", encoding="utf-8") as f:
        markdown = f.read()
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    page = template.replace("{{ Title }}", title).replace(
        "{{ Content }}", content)
    page = page.replace("href=\"/", f"href=\"{base_path}")
    page = page.replace("src=\"/", f"src=\"{base_path}")

    dest_dir = dirname(dest_path)
    if dest_dir:
        makedirs(dest_dir, exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(page)
