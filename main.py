def get_book_text(txt):
    with open(txt) as f:


        return f.read()
def get_num_words(txt):
    with open(txt) as f:
        doc = f.read()
        num_words = len(doc.split())
        return (print(f"Found {num_words} total words"))


def main():
   #print( get_book_text("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt"))
    get_num_words("/home/jbone/github.com/jbone658/bookbot/books/frankenstein.txt")



main()