class Solution {
private: 
    unordered_map<int,int> hm;
    int inf;
public:
    int coinChange(vector<int>& coins, int amount) {
        inf = amount+1;
        int ans = dfs(coins, amount);
        if(ans == inf){
            return -1;
        }
        else{
            return ans;
        }
    }
    int dfs(vector<int>& coins, int amount){
        if(amount == 0){
            return 0;
        }
        if(hm.find(amount) != hm.end()){
            return hm[amount];
        }
        int res = inf;
        for(auto c : coins){
            if(amount - c >= 0){
                res = min(res, 1+dfs(coins,amount-c));
            }
        }
        hm[amount] = res;
        return res;
    }
};
