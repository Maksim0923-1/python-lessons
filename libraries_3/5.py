import wave


def break_the_silence():
    with wave.open('wave.wav', 'rb') as source:
        params = source.getparams()
        size = source.getsampwidth()
        data = source.readframes(source.getnframes())

    result = bytearray()
    step = size * params.nchannels
    for i in range(0, len(data), step):
        frame = data[i:i + step]
        for j in range(0, step, size):
            value = int.from_bytes(frame[j:j + size], 'little', signed=True)
            if size == 1:
                value = frame[j] - 128
            if abs(value) > 5:
                result.extend(frame)
                break

    with wave.open('out.wav', 'wb') as output:
        output.setparams(params)
        output.writeframes(result)
