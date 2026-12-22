class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __getitem__(self, i):
        return self.songs[i]

    def __contains__(self, song):
        return song in self.songs

    def __str__(self):
        return f"Playlist ({len(self.songs)} songs)"

p = Playlist(["Track 1", "Track 2", "Track 3"])
print(p)
print("Length:", len(p))
print("Second song:", p[1])
print("Has Track 3?", "Track 3" in p)
