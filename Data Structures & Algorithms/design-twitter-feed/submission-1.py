from datetime import datetime, timezone
class Twitter:

    def __init__(self):
        self.following = {}
        self.tweets = [] # (-time, userId, tweet id)

    def postTweet(self, userId: int, tweetId: int) -> None:
        timestamp = datetime.now(timezone.utc).timestamp()
        self.tweets.append((-timestamp, userId, tweetId))
        

    def getNewsFeed(self, userId: int) -> List[int]:
        followees = self.following.get(userId, set())
        followees.add(userId)

        relevant_tweets = [t for t in self.tweets if t[1] in followees]

        most_recent = heapq.nsmallest(10, relevant_tweets)  
        return [tweetId for _, _, tweetId in most_recent]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.following:
            self.following[followerId] = set()
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following and followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
        
