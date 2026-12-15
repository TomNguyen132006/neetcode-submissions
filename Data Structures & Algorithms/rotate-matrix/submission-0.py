class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        l, r = 0, len(matrix)-1
        t, b = 0, len(matrix)-1
        store = deque()
        while t <= b or l<=r: 
            for i in range(l, r+1):
                store.append(matrix[t][i])
            
            for i in range(t+1, b+1):
                store.append(matrix[i][r])
            
            for i in range(t, b+1):
                matrix[i][r] = store.popleft()
            
            for i in range(r-1,l-1,-1):
                store.append(matrix[b][i])
                matrix[b][i] = store.popleft()
            
            for i in range(b-1,t,-1):
                store.append(matrix[i][l])
            
            for i in range(b-1,t-1,-1):
                matrix[i][l] = store.popleft()
            
            for i in range(l+1,r):
                matrix[t][i] = store.popleft()
            l+=1
            r-=1
            t+=1
            b-=1
        return None