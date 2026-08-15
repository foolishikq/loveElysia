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
    string s="bcbbbcba";
    int length=0;
    int left=0;
    unordered_map<char,int> count;
    count[s[0]]++;
    for(int right=1;right<s.size();right++){
        count[s[right]]++;
        if(count[s[right]]==3){
            length=max(length,right-left+1);
            count[s[left]]--;
            left++;
        }
    }
    cout<<length;
    
}