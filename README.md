# vban-py
Vban audio UDP network

# Notes:
- VBAN uses UDP port 6980 by default.
- Maximum VBAN payload is 1436 bytes, so in production you should choose packet sizes that stay below that limit.
- The example uses 16-bit PCM stereo at 48 kHz.

https://vb-audio.com/Voicemeeter/VBANProtocol_Specifications.pdf


Note : PIPEWIRE support VBAN Module
- https://docs.pipewire.org/page_module_vban_recv.html
- https://docs.pipewire.org/page_module_vban_send.html
