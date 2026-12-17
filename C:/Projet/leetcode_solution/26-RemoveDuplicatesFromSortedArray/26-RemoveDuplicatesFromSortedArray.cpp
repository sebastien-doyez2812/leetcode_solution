// Last updated: 17/12/2026 18:08:25
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        int shape = nums.size();
        int nbelemnts = 1;

        for (int i = 1; i < shape ; i ++){
           if (nums[i -1 ] != nums[i]){
                nums[nbelemnts ] = nums[i];
                nbelemnts ++; 
           };
        };
        return nbelemnts;
    };
};