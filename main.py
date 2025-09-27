from stats import get_num_words
from stats import num_str_in_txt






def get_book_text(txt):
    with open(txt) as f:


        return f.read()


def main():
   #print( get_book_text("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"))
    print(get_num_words("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"))
    
    print(num_str_in_txt("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"))


main()