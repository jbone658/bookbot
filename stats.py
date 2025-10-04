
def get_txt_from_file(txt):
    with open(txt) as f:
        doc = f.read() 
        print("read type:", type(doc))
        return(doc)   


def get_num_words(txt):
        doc = get_txt_from_file(txt)
        num_words = len(doc.split())
        return (f"Found {num_words} total words")

def sort_on(d):
    return d["num"]

     
def sort_char_count(text):
    sorted_list = []
    for ch in text:
         sorted_list.append({"char": ch, "num":text[ch]})


    sorted_list.sort(reverse=True, key=sort_on)
    return(sorted_list)
     


def num_str_in_txt(txt):
    doc = (get_txt_from_file(txt).lower())
    print(type(doc))
    letter_dict = {}
    for letter in doc:
        #if letter.isalpha():
            
        letter_dict[letter] = letter_dict.get(letter,0)+1
    
    return(letter_dict)
          

      
