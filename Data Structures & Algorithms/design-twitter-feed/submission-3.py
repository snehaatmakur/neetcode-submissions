class Twitter:

    def __init__(self):
        self.time = 0
        self.posts = {}
        self.follows = {}
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1

        if userId not in self.follows:
            self.follows[userId] = [userId]

        if userId not in self.posts:
            self.posts[userId] = [(self.time, tweetId)]
        else:
            self.posts[userId] += [(self.time, tweetId)]

    def getNewsFeed(self, userId: int) -> List[int]:
        if userId not in self.follows:
            self.follows[userId] = [userId]

        people = self.follows[userId]
        feed = []
        for personId in people:
            if personId in self.posts:
                feed += self.posts[personId]

        feed.sort(reverse=True)
        return [tweetId for time, tweetId in feed[:10]]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.follows:
            self.follows[followerId] = [followerId]

        if followeeId not in self.follows[followerId]:
            self.follows[followerId] += [followeeId]

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follows and followeeId in self.follows[followerId]:
            if followerId != followeeId:
                self.follows[followerId].remove(followeeId)
