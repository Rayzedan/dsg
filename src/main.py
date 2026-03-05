from constants import PUBLIC_PATH, STATIC_PATH
from file import clean_dir, copy_all

if __name__ == "__main__":
    clean_dir(PUBLIC_PATH)
    copy_all(STATIC_PATH, PUBLIC_PATH)
