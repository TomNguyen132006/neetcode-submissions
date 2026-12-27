class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            alive = True
            while alive and a < 0 and stack and stack[-1] > 0 :
                alive = -a > stack[-1]
                if abs(a) >= stack[-1]:
                    stack.pop()
            if alive:
                stack.append(a)
        return stack