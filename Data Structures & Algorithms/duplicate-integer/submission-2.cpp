#include <unordered_set>

class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        std::unordered_set<int> mySet;
        for (auto num:nums){
            if (mySet.contains(num)) return true;
            else{
                mySet.insert(num);
            }
        }

        return false;
    }
};