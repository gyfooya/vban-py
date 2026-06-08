#!/usr/bin/env python3

import socket
import struct
import numpy as np
import sounddevice as sd

PORT = 6980

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))

print(f"Listening on UDP {PORT}")

stream = None
sample_rate = None
channels = None

SR_TABLE = {
    0: 6000,
    1: 12000,
    2: 24000,
    3: 48000,
    4: 96000,
    5: 192000,
    6: 384000,
    7: 8000,
    8: 16000,
    9: 32000,
    10: 64000,
    11: 128000,
    12: 256000,
    13: 11025,
    14: 22050,
    15: 44100,
    16: 88200,
    17: 176400,
    18: 352800,
}

while True:
    packet, addr = sock.recvfrom(1500)

    if len(packet) < 28:
        continue

    magic, fmt_sr, fmt_nbs, fmt_nbc, fmt_bit, stream_name, frame = \
        struct.unpack("<4sBBBB16sI", packet[:28])

    if magic != b"VBAN":
        continue

    sr = SR_TABLE[fmt_sr & 0x1F]
    ch = fmt_nbc + 1

    if stream is None:
        sample_rate = sr
        channels = ch

        stream = sd.OutputStream(
            samplerate=sample_rate,
            channels=channels,
            dtype="float32",
        )
        stream.start()

        print(
            f"Stream: {stream_name.rstrip(b'\\0').decode()} "
            f"{sample_rate}Hz {channels}ch"
        )

    pcm = np.frombuffer(packet[28:], dtype="<i2")
    pcm = pcm.astype(np.float32) / 32768.0

    if channels > 1:
        pcm = pcm.reshape(-1, channels)

    stream.write(pcm)
