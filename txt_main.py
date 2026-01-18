import Scry_API, txt_files.textFileHandler as textFileHandler


def get_Search_List() -> list:
    filename = './txt_files/cards_to_search.txt'
    content = textFileHandler.get_Text(filename)
    return content


def search_Card(scry: Scry_API.Scryfall_API, card_name: str):
    card_Data = scry.request_Card_Data(card_name)

    if(scry.check_Valid_Card(card_Data, False)):
        return [card_name, card_Data['prices']['usd']]
    else:
        return [card_name, 'NA']
    

def write_To(filename: str, content: list):
    filepath = f'./txt_files/{filename}'
    textFileHandler.write_Text(filepath,content)


def main():
    scry = Scry_API.Scryfall_API()
    
    unable_to_search_list = []
    sell_list = []

    search_List = get_Search_List()

    for each_card in search_List:
        card = search_Card(scry, each_card)
        
        if(card[1] == 'NA'):
            unable_to_search_list.append(card)
        elif(float(card[1]) > 2.0):
            sell_list.append(card)
    
    write_To('cards_to_sell.txt', sell_list)
    write_To('unable_to_search.txt', unable_to_search_list)
    

if(__name__ == "__main__"):
    main()