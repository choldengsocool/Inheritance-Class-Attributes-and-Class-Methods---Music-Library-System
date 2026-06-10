class Song:
    # Class attributes
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update class-level tracking
        type(self).add_song_to_count()
        type(self).add_to_genres(self.genre)
        type(self).add_to_artists(self.artist)
        type(self).add_to_genre_count(self.genre)
        type(self).add_to_artist_count(self.artist)

    @classmethod
    def add_song_to_count(cls):
        if not hasattr(cls, 'count') or cls.count is None:
            cls.count = 0
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        if not hasattr(cls, 'genres') or cls.genres is None:
            cls.genres = []
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        if not hasattr(cls, 'artists') or cls.artists is None:
            cls.artists = []
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        if not hasattr(cls, 'genre_count') or cls.genre_count is None:
            cls.genre_count = {}
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artist_count(cls, artist):
        if not hasattr(cls, 'artist_count') or cls.artist_count is None:
            cls.artist_count = {}
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
