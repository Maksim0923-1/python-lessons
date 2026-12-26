import wave


def chip_and_dale(number):
    with wave.open('in.wav', 'rb') as source:
        params = source.getparams()
        frames = source.readframes(source.getnframes())
        size = source.getsampwidth()

    with wave.open('out.wav', 'wb') as result:
        result.setparams(params)
        for i in range(0, len(frames), size * number):
            result.writeframesraw(frames[i:i + size])
