class Solution {
public:
    vector<int> asteroidCollision(vector<int>& asteroids) {
        vector<int> ast;
        for(auto a : asteroids){
            bool alive = true;
            while(alive and a<0 and !ast.empty() and ast.back() > 0 ){
                alive = -a > ast.back();
                if (abs(a) >= ast.back()){
                    ast.pop_back();
                }
            }
            if(alive){
                ast.push_back(a);
            }
        }
        return ast;
    }
};