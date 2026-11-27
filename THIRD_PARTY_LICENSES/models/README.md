# The model

RNNoise's weights are part of this archive, in
`bin/_internal/weights/rnnoise/rnnoise10Gb_15.safetensors` (11 MB). They are
[Xiph's RNNoise](https://github.com/xiph/rnnoise) model `rnnoise10Gb_15`, from
the official data archive, released under the BSD 3-Clause licence
([BSD-3-Clause.txt](BSD-3-Clause.txt)), as converted to SafeTensors by the
audio.cpp project, from whose source tree, at the commit
`bin/_internal/native.json` names, the build copies them, checked against the
sha256 `spec.BUNDLED_SHA256` pins (in the add-on's source,
`rnnoise_addon/spec.py`).
