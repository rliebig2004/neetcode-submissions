class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # taken : stores taken courses
        # count += 1

        # numCourses = # required courses to take 
        # prerequisites[i] = [a, b] -> take b first then a
        # return (bool) -> count == numCourses

        # cases where results fail:
        # course isn't available 

        preMap = {i: [] for i in range(numCourses)}

        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visiting = set()

        def dfs(crs):
            if crs in visiting:
                return False
            
            if preMap[crs] == []:
                return True

            visiting.add(crs)
            
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            
            visiting.remove(crs)
            preMap[crs] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
            
        return True
        
