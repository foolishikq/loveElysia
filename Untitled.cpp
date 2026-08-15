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
    vector<int> nums = {3, 4, 5, 1, 12, 14, 13};
    vector<int> results;
    
    // ========== 第1步：找到顺序前缀 ==========
    // 思路：从第一个元素开始，只要当前元素 == 前一个元素+1，就加入前缀
    results.push_back(nums[0]);  // 第一个元素一定属于顺序前缀
    for (int i = 1; i < nums.size(); i++) {
        if (nums[i] == nums[i - 1] + 1) {
            results.push_back(nums[i]);  // 是连续的，加入前缀
        } else {
            break;  // 不连续了，顺序前缀结束，直接跳出
        }
    }
    
    // ========== 第2步：计算顺序前缀的和 ==========
    // 思路：把 results 里的所有元素加起来
    int mini = 0;
    for (int i = 0; i < results.size(); i++) {
        mini += results[i];
    }
    cout << "顺序前缀和 = " << mini << endl;  // 调试用
    
    // ========== 第3步：将 nums 排序，方便查找 ==========
    // 思路：从小到大排序，判断某个数字是否在 nums 中
    sort(nums.begin(), nums.end());
    
    // ========== 第4步：找最小缺失整数 ==========
    // 思路：从 mini 开始，如果 mini 在 nums 中，就 +1 继续检查
    // 直到找到一个不在 nums 中的数字，就是答案
    int result = mini;  // 从顺序前缀和开始找
    
    // 用循环检查 result 是否在 nums 中
    while (true) {
        bool found = false;  // 标记 result 是否在 nums 中
        
        // 遍历 nums，检查 result 是否存在
        for (int i = 0; i < nums.size(); i++) {
            if (nums[i] == result) {
                found = true;  // 找到了
                break;  // 不用继续找了
            }
        }
        
        if (!found) {
            // result 不在 nums 中，它就是答案
            cout << "答案是: " << result << endl;
            break;  // 结束循环
        }
        
        // result 在 nums 中，继续找下一个
        result++;
    }
    
    return 0;
}