
# Total word count
# Most common word
# How many unique words



def textanalyzer(t):
  #break the string into words using list and spliter
  
  new_text = t.split(" ")
  total_count = len(new_text)
  print(f"the entire text is {total_count} long")
  #create dictionary
  common_word = {}
  
  for word in new_text:
    if word not in common_word:
      common_word[word] = 1
    else:
      common_word[word] += 1
  

  #call the functions and print
  most_word = most_common_word(common_word)
  print(most_word)
  most_unique = unique_word(common_word)
  print(most_unique)
  


#def create_dicty(new_text):
  

def most_common_word(common_word):
  max_sizeval = 0
  max_sizekey = ''
  
  for key, val in common_word.items():
    if val > max_sizeval:
      max_sizeval = val
      max_sizekey = key
  return f"the most common word is '{max_sizekey}' which appeared {max_sizeval} times"

def unique_word(common_word):
  #unique count 
  count = 0
  for key , val in common_word.items():
    if val == 1 :
      count += 1
  return f"unique words are {count} in total"

  



  
  


 
  
text = "the cat sat on the mat the cat loved the mat and the cat"
textanalyzer(text)






