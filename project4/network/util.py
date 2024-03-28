import math
def num_page(posts):
    # Returns how many pages there will by for give amount of posts ex. 34 = 4 (1. 10, 2.10, 3.10 4.4)
    num_of_pages = math.ceil(len(posts) / 10)
    return num_of_pages

def assign_posts(posts, page_number):
    if page_number == 0:
        # If there are more than 10 posts slice array and return first 10 posts
        if len(posts) > 10:
            return posts[0:10]
        # Otherwise return all posts
        return posts
    upper_bound = page_number * 10 + 10
    if upper_bound > len(posts):
        upper_bound = len(posts)
    return posts[page_number*10:upper_bound]