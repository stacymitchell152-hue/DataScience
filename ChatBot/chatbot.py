import pandas as pd

# create a dataframe

df = pd.read_csv("health_data.csv")


# print the greeting message from the chat bot

print("healthBot: HI! I'm a simple bot. ask me out a sympton ort quit")

# set a continous loop to diffrent user questions 

while True:
    # let the user enter their prompts 

    user_promt = input("\nyou: ").lower() #converts user promts to lowercase

    # CHECK on the user input 

    if user_promt == 'quit':
        print("\nHealthBot: Goodbye! stay healthy.")
        break


     # ?create librarian Loop\

    found_answer = False

    for index, row  in df.iterrows():

            # claen the data keywords from the dataset

        keyword_list = str(row['Keywords']).split(',')


            # check every key word on the row 

        for word in keyword_list:

            clean_word = word.strip().lower()


            # check if the word exists in the user promt / input



            if  clean_word in user_promt:

                print("HealthBot:", row['esponse'])

                # update the found answer to be true since matching word is found from the promt 

                found_answer = True

                break # this prevents furthur search throuth or within the data set 

            if found_answer:
                break  # this stops searching for other answers since an answer has been found 

    if not found_answer:
        print("HealthBot: i dont know that one. try asking about fever or diet. ")
        
            











