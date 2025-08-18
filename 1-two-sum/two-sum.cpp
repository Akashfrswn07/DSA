class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        map<int,int> mpp;
       
        for(int i=0;i<nums.size();i++){
            int first=nums[i];
             int b=target-first;
            if(mpp.find(b)!=mpp.end()){
                return {mpp[b],i};
               
            }
            else
                mpp[first]=i;
        }
         return {-1,-1};
    }

};