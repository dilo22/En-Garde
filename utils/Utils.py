from collections import Counter


class Utils:
    def __init__(self):
        pass

    def verifie_list_contenant_element(self, list1, list2):
        counter1 = Counter(list1)
        counter2 = Counter(list2)

        return all(counter2[element] <= counter1[element] for element in counter2)
