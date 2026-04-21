def get_frames(signal, size, overlap):
    step = int(size * (1 - overlap))
    
    for i in range(0, len(signal) - size + 1, step):
        yield signal[i:i + size]


signal = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for frame in get_frames(signal, size=4, overlap=0.5):
    print(frame)