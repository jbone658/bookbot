from stats import get_num_words
from stats import num_str_in_txt
from stats import sort_char_count
import sys

source = "/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"



#def get_book_text(txt):
    #with open(txt) as f:


        #return f.read()
    


def book_report(ordered_list):
    for item in ordered_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")





def main():
   #print( get_book_text("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"))
    print(get_num_words(source))
    
    #print(num_str_in_txt("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"))
    #book_report(sort_char_count(num_str_in_txt(source)))

    if len(sys.argv) <2 :
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    text = sys.argv[1]
    #num_str_in_txt = get_num_words(text)
    book_report(sort_char_count(num_str_in_txt(text)))


main()