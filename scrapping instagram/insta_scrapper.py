import instaloader

bot = instaloader.Instaloader()
profile = instaloader.Profile.from_username(bot.context, 'codieryan_version')

print(type(profile))

print("1)username:", profile.username)
print("2)user ID:",profile.userid)
print("3)Number of posts:", profile.mediacount)
print("4)followers:", profile.followers)
print("5)followees", profile.followees)
print("6)BIO:", profile.biography,profile.external_url)


bot.login(user="codieryan_version",passwd="aryankali2")
bot.interactive_login("codieryan_version")


#REtrive usernames of all followers 

followers = [follower.username for follower in profile.get_followers()]

#Retrieve usernames of all followees
followees = [followee.username for followee in profile.get_followees() ]
print("7)followers:", followers)
print("8)followees:", followees)


#Load new profile 

profile = instaloader.Profile.from_username(bot.context, 'wwe')

#Get all posts in a generator object 
posts = profile.get_posts()

#Iterate and download 

for index, post in enumerate(posts, 1):
    bot.download_post(post, target=f"{profile.username}_{index}")

