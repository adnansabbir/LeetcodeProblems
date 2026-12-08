class RandomizedSet:

    def __init__(self):
        self.hashmap = {}
        self.nums =[]
        

    def insert(self, val: int) -> bool:
        if val in self.hashmap:
            return False
        index = len(self.nums)
        self.hashmap[val] = index
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.hashmap:
            return False
        index = self.hashmap[val]
        lastvalue = self.nums[-1]
        
        self.nums[index] = lastvalue
        self.nums.pop()
        self.hashmap[lastvalue] = index
        del self.hashmap[val]
        return True        

    def getRandom(self) -> int:
        return random.choice(self.nums)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()