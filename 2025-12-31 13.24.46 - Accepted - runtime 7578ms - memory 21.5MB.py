class Solution:
    def maxScore(self, n: int, k: int, stayScore: List[List[int]], travelScore: List[List[int]]) -> int:
        # dp[day][city] = max points that can be earned being at city on day
        # Initialize: on day 0, tourist can start at any city
        dp = [[0] * n for _ in range(k + 1)]
        
        # For day 0, no points earned yet
        for day in range(1, k + 1):
            for curr_city in range(n):
                # Option 1: Stay in current city (came from same city yesterday)
                stay_points = dp[day - 1][curr_city] + stayScore[day - 1][curr_city]
                
                # Option 2: Traveled from another city
                max_travel = 0
                for prev_city in range(n):
                    if prev_city != curr_city:
                        travel_points = dp[day - 1][prev_city] + travelScore[prev_city][curr_city]
                        max_travel = max(max_travel, travel_points)
                
                dp[day][curr_city] = max(stay_points, max_travel)
        
        return max(dp[k])