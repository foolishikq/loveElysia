#include <iostream>
#include <cstdlib> 
#include <ctime>   
#include <string>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>
using namespace std;

int main() {
    int nums[3]={1,1,2};
//    int a=nums.size();
    for(int slow=0;slow<nums.size();slow++){
        for(int fast=0;fast<nums.size();fast++){
            if(nums[slow]==nums[fast]){
                nums.erase(nums.begin()+fast);
                fast--;
                a--;
            }
        }}
    cout<<a<<endl;
    for(int i=0;i<a;i++){
        cout<<nums[i]<<" ";
    }
    return 0;
}
