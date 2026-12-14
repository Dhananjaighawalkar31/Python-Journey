class MediaPlayer:

    def play(self):
        print("Playing media...")

class AudioPlayer(MediaPlayer):
    def __init__(self,file_name):
        self.file_name = file_name

    def play(self):
        super().play()    
        print(f"Playing audio: {self.file_name}")

class VideoPlayer(MediaPlayer):

    def __init__(self,file_name):
        self.file_name = file_name
    def play(self):
        super().play()
        print(f"Playing video: {self.file_name}")

class StreamingPlayer(MediaPlayer):
    def __init__(self,file_name):
        self.file_name = file_name
    def play(self):
        super().play() 
        print(f"Streaming online: {self.file_name}")    

# Individual object testing

audio = AudioPlayer("Believer.mp3")
video = VideoPlayer("Avengers.mp4")
streaming = StreamingPlayer("Interstellar")

print("Individual Testing")
audio.play()
video.play()
streaming.play()


# Runtime polymorphism using a list

print("\nPolymorphism Testing")

players = [audio, video, streaming]

for player in players:
    player.play()                       