class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
        freqSorted = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        result = []
        for key, value in freqSorted.items():
            if k == 0:
                break
            result.append(key)
            k -= 1

        return result