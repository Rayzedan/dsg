from constants import PUBLIC_PATH, STATIC_PATH
from file import clean_dir, copy_all, generate_page_all
import sys

if __name__ == "__main__":
    base_path = "/"
    if len(sys.argv) > 1:
        base_path = sys.argv[1]
    clean_dir(PUBLIC_PATH)
    copy_all(STATIC_PATH, PUBLIC_PATH)
    generate_page_all("./content/", "./template.html", "./docs/", base_path)
