def num_page(posts):
    # Returns how many pages there will by for give amount of posts ex. 34 = 4 (1. 10, 2.10, 3.10 4.4)
    num_of_pages = int(len(posts) / 10)
    if num_of_pages != 0:
        if num_of_pages == 1:
            return num_of_pages + 1
        return num_of_pages
    return 1