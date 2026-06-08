#!/usr/bin/env python3

import socket
import struct
import sounddevice as sd

DEST_IP = "192.168.1.100"
PORT = 6980

STREAM_NAME = "Audio1"

RATE = 48000
CHANNELS = 2
BLOCKSIZE = 256

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# VBAN sample-rate index table
VBAN_SR = {
    6000: 0,
    12000: 1,
    24000: 2,
    48000: 3,
    96000: 4,
    192000: 5,
    384000: 6,
    8000: 7,
    16000: 8,
    32000: 9,
    64000: 10,
    128000: 11,
    256000: 12,
    11025: 13,
    22050: 14,
    44100: 15,
    88200: 16,
    176400: 17,
    352800: 18,
}

sr_index = VBAN_SR[RATE]

frame_counter = 0


def build_header(samples):
    global frame_counter

    header = struct.pack(
        "<4sBBBB16sI",
        b"VBAN",
        sr_index,              # format_SR
        samples - 1,           # format_nbs
        CHANNELS - 1,          # format_nbc
        0x01,                  # PCM 16-bit
        STREAM_NAME.encode().ljust(16, b"\0"),
        frame_counter,
    )

    frame_counter += 1
    return header


def callback(indata, frames, time, status):
    if status:
        print(status)

    pcm = (indata * 32767).astype("<i2")

    header = build_header(frames)
    packet = header + pcm.tobytes()

    sock.sendto(packet, (DEST_IP, PORT))


with sd.InputStream(
    samplerate=RATE,
    channels=CHANNELS,
    dtype="float32",
    blocksize=BLOCKSIZE,
    callback=callback,
):
    print(f"Sending VBAN to {DEST_IP}:{PORT}")
    input("Press Enter to stop...\n")
