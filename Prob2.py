def favoriteGenre(userMap, genreMap):
    songtogenre={}

    for genre,songs in genreMap.items(): #O(n) - we need to be able to tell songs belond to which genre so build a song to genre map
        for song in songs:
            songtogenre[song]=genre
    
    res={}

    for user,songs in userMap.items(): #O(m) - so in total O(m*n) (n from line 14) - for each user we need to do genre max count, 
        #so iterate over users and thier songs
        res[user]=[] #add a list for each user in res dict
        max_count=0 #reset it to 0 for each user
        countmap={} #reset countmap too
        for song in songs: #O(n)
            genre=songtogenre[song] #go over each song, get genre
            countmap[genre]=countmap.get(genre,0)+1 #update countmap
            max_count=max(max_count,countmap[genre]) #get max out of it

        for genre,count in countmap.items(): #once you go over all songs, get count of each genre and see which is max(1 or more)
            if count==max_count:
                res[user].append(genre) #and add to res[user] dict
    return res


userSongs = {
    "David": ["song1", "song2", "song3", "song4", "song8"],
    "Emma": ["song5", "song6", "song7"]
}

songGenres = {
    "Rock": ["song1", "song3"],
    "Dubstep": ["song7"],
    "Techno": ["song2", "song4"],
    "Pop": ["song5", "song6"],
    "Jazz": ["song8", "song9"]
}

res = favoriteGenre(userSongs, songGenres)
print(res)
