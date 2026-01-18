def get_Text(filename: str) -> list:
    path = f'{filename}'
    text_List = []

    with open(path, 'r') as text_file:
        for each_line in text_file:
            each_line_text = each_line.strip()
            
            if(each_line_text in text_List):
                continue

            text_List.append(each_line_text)
        text_file.close()
    return text_List

def write_Text(filename: str, list_of_lists: list) -> None:
    path = f'{filename}'

    current_file_text_list = get_Text(filename)

    with open(path, 'a') as text_file:
        for each_list in list_of_lists:
            if(each_list[1] == "NA"):
                add_text = f'{each_list[0]}'
            else:
                add_text = f'{each_list[0]} {each_list[1]}'

            if(add_text in current_file_text_list):
                continue

            text_file.write(add_text+'\n')
        text_file.close()

#if(__name__ == "__main__"):
    #get_Text('cards_to_search.txt')
    #write_Text('unable_to_search.txt', [['test', '0.10'], ['aah','2.0'],['goo','3.0'],['ee','3']])