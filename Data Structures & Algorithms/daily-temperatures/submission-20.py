class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        final = [0] * len(temperatures)
        tempo = []
        for i, temp in enumerate(temperatures):
            while(len(tempo)>0 and tempo[-1][1] < temp):
                final[tempo[-1][0]] = i - tempo[-1][0] 
                tempo.pop()
            tempo.append([i,temp])
        
        return final