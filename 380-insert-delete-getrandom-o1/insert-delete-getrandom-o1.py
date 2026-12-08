import random 

class RandomizedSet:

    def __init__(self):
        self.random_dict = {}
        self.random_list = []
        

    def insert(self, val: int) -> bool:
        if self.random_dict.get(val) == None:
            self.random_dict[val] = len(self.random_list)
            self.random_list.append(val)
            # print("insert", self.random_list, self.random_dict)
            return True

        # print("insert", "skipped")
        return False

    def remove(self, val: int) -> bool:
        if self.random_dict.get(val) == None:
            # print("remove", "skipped")
            return False
        idx, last_idx = self.random_dict[val], len(self.random_list) - 1
        # print(self.random_list, idx, last_idx)
        self.random_list[idx], self.random_list[last_idx] = self.random_list[last_idx], self.random_list[idx]
        self.random_list.pop()
        self.random_dict[val] = None
        if idx != last_idx:
            self.random_dict[self.random_list[idx]] = idx
        # print("remove", self.random_list)
        return True

    def getRandom(self) -> int:
        idx = random.randint(0, len(self.random_list) - 1)
        # print("get", self.random_list, idx)
        return self.random_list[idx]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()