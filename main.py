import scratchattach as sa


def display_data(user):
  if user.does_exist():
    pass
  else:
    print("That user no longer exists")
  print(f"{user.username}: In {user.country}")
  print("")
  print(f"About me: \n{user.about_me}")
  print("\n")
  print(f"WIWO: \n {user.wiwo}")
  print("")
  if user.is_following("griffpatch"):
    print(f"{user.username} is following Griffpatch.")
  else:
    print(f"{user.username} is not following Griffpatch :O")
  print(f"{user.username} currently has {user.message_count()} messages")
  if user.does_exist():
    print(f"{user.username} has {user.project_count()} projects")
  print(f"{user.username} has loved {user.loves_count()} projects")
  if user.does_exist():
    print(f"{user.username} has favorited {user.favorites_count()} projects")
  if user.does_exist() and user.project_count() > 0:
    projects = user.projects(limit=1, offset=0)
    project = projects[0]
    print(f"Most recent project: {project.title}")
    recent_comment = user.comments(limit=1, page=1)[0]
    print(f"Most recent comment on user's profile: {recent_comment.content} written by {recent_comment.author_name}")

  if user.loves_count() > 0:
    recent_love = user.loves(limit=1, offset=0, get_full_project=False)[0]
    print(f"Most recent project loved: {recent_love.title} by {recent_love.author_name}")
    print(f"Link to that project: {recent_love.url}")
    if user.is_following(recent_love.author_name):
      print(f"{user.username} is following {recent_love.author_name}.") # is the user following the creator of most recent love?
    else:
      print(f"{user.username} is not following {recent_love.author_name}.")

  # recent_fave = user.favorites(limit=1, offset=0)[0]
  # print(f"Most recent project favorited: {recent_fave.title} by {recent_fave.author_name}")
  # if user.is_following(recent_fave.author_name):
  #   print(f"{user.username} is following {recent_fave.author_name}.") # is the user following the creator of most recent fave?
  # else:
  #   print(f"{user.username} is not following {recent_fave.author_name}.")



def main():
  print("Enter the username of a Scratch user below.")
  print("Try a deleted user to access data that you normally could not.")
  username = input("")
  try:
    scratch_user = sa.get_user(username)
  except:
    print("That user does not exist")
    return
  
  display_data(scratch_user)

main()
