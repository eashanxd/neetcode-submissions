class Solution {
public:
    bool isPalindrome(string s) {
        int left = 0;
        int right = s.size() - 1;

        while(left < right){
            if(!std::isalnum(s.at(left)) && !std::isalnum(s.at(right))){
                left++;
                right--;
                continue;
            }
            else if(!std::isalnum(s.at(left))  && std::isalnum(s.at(right))){
                left++;
                continue;
            }
            else if(std::isalnum(s.at(left)) && !std::isalnum(s.at(right))){
                right--;
                continue;
            }
            else{
                if (std::tolower(s.at(left)) != std::tolower(s.at(right))){
                    return false;
                }
                else{
                    left++;
                    right--;
                }
            }
        }

        return true;
    }
};
