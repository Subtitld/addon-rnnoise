"""What this add-on runs: RNNoise, through audio.cpp.

Copyright 2026 Subtitld contributors
SPDX-License-Identifier: Apache-2.0

Everything that differs between Subtitld's audio.cpp separators is here; the
rest of the package is the same in each of them.
"""

ENV_PREFIX = 'RNNOISE'               # options arrive as RNNOISE_<KEY>
MODEL_NAME = 'RNNoise'

# audio.cpp: the family, the task its session runs, and the load options.
# RNNoise is one of audio.cpp's built-in audio utilities.
FAMILY = 'builtin_audio_utils'
CMAKE_MODEL = 'builtin_audio_utils'  # its target in audio.cpp's CMakeLists (AUDIOCPP_MODELS)
TASK = 's2s'
LOAD_OPTIONS = {'utility': 'rnnoise'}

# What the model takes and gives back. RNNoise cleans speech of noise at
# 48 kHz mono; the add-on takes what it keeps as the voice, and the rest of
# the mix as the background.
RATE = 48000
CHANNELS = 1
OUTPUT = None                        # the named audio output; None for the session's single output

# The mix goes through in pieces of CHUNK_SEC, each overlapping the one before
# by OVERLAP_SEC, crossfaded: progress, a cancel between pieces, and memory
# that stays the same for a two-hour film.
CHUNK_SEC = 30.0
OVERLAP_SEC = 1.0

# How many frames the model's output lags its input; the add-on shifts it back
# so that the mix minus the voice leaves no echo of it in the background.
# RNNoise works in 10 ms frames and lags by two of them.
DELAY_FRAMES = 960

# The shortest piece the model takes; a shorter one (the end of a video, or a
# short clip) gets silence after it, which is cut off again.
MIN_PIECE_SEC = 0.0

# Where the weights come from: in the archive. tools/build_native.py copies
# them from the audio.cpp tree at its pinned commit, checked by sha256.
MODEL_REPO = ''
MODEL_REVISION = ''
MODEL_DIRNAME = ''
MODEL_FILES = ()
MODEL_FILE = ''
BUNDLED_WEIGHTS = ('rnnoise', 'rnnoise10Gb_15.safetensors')  # under assets/framework/audio_utilities
BUNDLED_SHA256 = '60dc1bf25427fad2a4ba84482fc1ebc6ceddb53b58c8a0ea605a1e1dfc7cd87d'

# Memory and speed, for the messages.
RAM_GB = 0.3

# The weights' licence, in THIRD_PARTY_LICENSES/models/.
MODEL_LICENCE = 'BSD-3-Clause.txt'
