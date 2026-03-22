import argparse
import os
from ebooklib import epub
from bs4 import BeautifulSoup
from ebooklib.epub import EpubItem


def epub_func(epub_filepath: str):

    if not os.path.exists(epub_filepath):
        filename = epub_filepath.split('/')[-1]
        print(f'{filename} not found. Invalid argument')
        return

    if not (epub_filepath.endswith('.epub')):
        filename = epub_filepath.split('/')[-1]
        print(f'{filename} is not .epub. Invalid argument')
        return


    book = epub.read_epub(epub_filepath)

    print(book.title)
    book_items: list[EpubItem] = list(book.get_items())

    total: int = 0

    for item in book_items:
        parsed_item = BeautifulSoup(item.get_content(), features="xml")
        item_length = len(parsed_item.get_text().split())
        total += item_length

    print(f"{total:,} words")


def main():

    arg_parser = argparse.ArgumentParser(description='Calculates amount of words in book of epub extension')
    arg_parser.add_argument('input', type = str, nargs="+", default=None, help = 'Path to epub file')

    args = arg_parser.parse_args()

    epub_filepaths: str = args.input

    if epub_filepaths is None:
        print('No arguments provided')
        exit(1)

    print()
    for epub_file in epub_filepaths:
        epub_func(epub_file)
        print()


if __name__ == '__main__':
    main()
