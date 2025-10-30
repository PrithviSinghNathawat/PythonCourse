import pandas

data = pandas.read_csv("NATO-alphabet-start/NATO-alphabet-start/nato_phonetic_alphabet.csv")

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
    
phonetic_dict={row.letter:row.code for (index, row) in data.iterrows()}


#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

user_input=input("enter the statement:").upper()

phonetic_list=[phonetic_dict[x] for x in user_input if x in phonetic_dict]

print(phonetic_list)
