from typing import Dict, List
from collections import defaultdict

class Solution:
    def favoritegenre(
        self,
        userSongs: Dict[str, List[str]],
        songGenres: Dict[str, List[str]]
    ) -> Dict[str, List[str]]:

        # Step 1: Create a reverse mapping
        # Song -> Genre
        song_to_genre = {}

        for genre, songs in songGenres.items():

            for song in songs:
                song_to_genre[song] = genre

        result = {}

        # Step 2: Process each user's listening history
        for user, songs in userSongs.items():

            # Store the frequency of each genre
            genre_count = defaultdict(int)

            max_count = 0

            # Count how many songs belong to each genre
            for song in songs:

                # Ignore songs without a known genre
                if song not in song_to_genre:
                    continue

                genre = song_to_genre[song]

                genre_count[genre] += 1

                # Track the maximum genre frequency
                max_count = max(
                    max_count,
                    genre_count[genre]
                )

            # Step 3: Collect all genres having
            # the maximum frequency
            result[user] = [
                genre
                for genre, count in genre_count.items()
                if count == max_count
            ]

        return result


# Time Complexity: O(S + L + U)
#
# S = total number of songs in songGenres.
# L = total number of song entries across all users.
# U = number of users.
#
# Building the reverse hash map takes O(S).
# Counting genres across all users takes O(L).
# Collecting favorite genres takes at most O(L).
# Processing all users takes O(U).
#
# Overall: O(S + L + U).


# Auxiliary Space Complexity: O(S + G)
#
# S = total number of songs in songGenres.
# G = total number of genres.
#
# Reverse song-to-genre mapping: O(S).
# Genre frequency dictionary for one user: O(G).
#
# The frequency dictionary is recreated for each user.
#
# Overall: O(S + G), excluding the output.


# Output Space Complexity: O(U + F)
#
# U = number of users.
# F = total number of favorite genres returned
# across all users.