import instaloader

insta - instaloader.instaloader()

username = imput("Enter the username:  ")

provile = instaloader.provile.from_username(insta.context username)

print("username:,provile.username")
print("Number of posts: ", provile.mediacount)
print("followers: ", provile.followers)
print("Bio: ", provile.biography)
