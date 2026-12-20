class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int length = 1;
        int left = 0;
        int right = 0;

        //basecases
        if(s == "") return 0;
        if(s.size() == 1) return 1;

        unordered_set<char> seen;
        while(right < s.size()){
            if(seen.count(s[right])){
                seen.erase(s[left]);
                left++;
            }
            else{
                seen.insert(s[right]);
                length = std::max(length, right - left + 1);
                right++;
            }
        }

        return length;
    }
};