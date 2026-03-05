from os import listdir, mkdir
from os.path import isfile, isdir, join, exists
from shutil import copy, rmtree


def clean_dir(dir: str):
    if not isdir(dir):
        raise ValueError(f"Expected dir: got {dir}")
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
