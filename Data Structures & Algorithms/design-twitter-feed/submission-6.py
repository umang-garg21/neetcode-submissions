import time

class Twitter:

    class TwitterUser():
        def __init__(self, userid):
            self.userid= userid
            self.followers = set()
            self.followee = set()
            self.followers.add(userid)
            self.tweets = []
        
        def addtweet(self, tweetid):
            cur_time= time.time()
            self.tweets.append((-cur_time, tweetid))

    # class Tweets():           # handles tweetID and corresponding info
    #     def __init__(self):
    #         self.

    def __init__(self):
        # twitter data structure

        self.database= dict() # set of twitter user objects


    def postTweet(self, userId: int, tweetId: int) -> None:

        if userId not in self.database:
            user = self.TwitterUser(userId)
            self.database[userId]= user
        
        self.database[userId].addtweet(tweetId)

        #print("userID, user tweets:", userId, user.tweets)


    def getNewsFeed(self, userId: int) -> List[int]:
        
        if userId not in self.database:
            return []
        # get all followers for userId; retrieve top-k
        heap= []
        res=[]
        # get number of followers
        followers= self.database[userId].followers
        print("followers", followers)
        # n followers, each with different number of posts
        # how to iterate multiple lists in parallel... ptrs[i]-=1; unless multi-threading, has to be in for-loop

        for k in range(10):
            for i, followid in enumerate(followers):
                
                #print("i, followers", i, followers)
                n_tweets = len(self.database[followid].tweets)
                #print("n_tweets-1-k", n_tweets-1-k)
                # print("n_tweets", n_tweets)
                if n_tweets-1-k>=0:
                    # get tweet of followers and push in heap
                    heapq.heappush(heap, self.database[followid].tweets[n_tweets-1-k])

        #print("heap", heap)
        for k in range(10):
            if not heap:
                break
            res.append(heapq.heappop(heap)[1])
            
        #print("res", res)
        return res


    def follow(self, followerId: int, followeeId: int) -> None:

        #if followerId not in self.database or followeeId not in self.database:
        #    assert("Invalid Id access requested!")
        #else:
        if followerId not in self.database:
            user = self.TwitterUser(followerId)
            self.database[followerId]= user

        if followeeId not in self.database:
            user = self.TwitterUser(followeeId)
            self.database[followeeId]= user

        self.database[followerId].followers.add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:

        #print("self.database[followerId].followers before", self.database[followerId].followers)

        if followeeId in self.database[followerId].followers:
            #print("Here")
            self.database[followerId].followers.remove(followeeId)
        
        #print("self.database[followerId].followers after", self.database[followerId].followers)
    
        