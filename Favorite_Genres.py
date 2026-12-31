# Time Complexity : O(U * S) where U is number of users and S is number of songs
# Space Complexity : O(S)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No

# Your code here along with comments explaining your approach
# Using HashMaps
# Create a reverse mapping of songs to genres for O(1) lookup
# Iterate through each user and initialize genre frequencies
# Count the frequency of each genre and track maximum frequency
# Collect all genres tied for the maximum frequency

class Solution:
    def favoriteGenres(self, userSongs: dict, songGenres: dict) -> dict:
        songsdict = {}
        result = {}
        for genre in songGenres:
            for song in songGenres[genre]:
                songsdict[song] = genre
        for user in userSongs:
            genredict = {}
            maxfreq = 0
            result[user] = []
            for song in userSongs[user]:
                if song in songsdict:
                    genre = songsdict[song]
                    if genre not in genredict:
                        genredict[genre] = 1
                    else:
                        genredict[genre] += 1
                    maxfreq = max(maxfreq, genredict[genre])
            for genre in genredict:
                if genredict[genre] == maxfreq:
                    result[user].append(genre)

        return result


userSongs = { "David": ["song1", "song2", "song3", "song4", "song8"], "Emma": ["song5", "song6", "song7"]}
songGenres = { "Rock": ["song1", "song3"], "Dubstep": ["song7"], "Techno": ["song2", "song4"], "Pop": ["song5", "song6"], "Jazz": ["song8", "song9"]}
sol = Solution()
print(sol.favoriteGenres(userSongs, songGenres))
        