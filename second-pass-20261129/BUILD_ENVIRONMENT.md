# Build environment

The restored executor contained XeTeX binaries and the base TeX tree but no usable format cache, filename database or Japanese packages. An isolated format was generated from the installed LaTeX 2024-11-01 kernel with its English hyphenation patterns. The existing Noto fonts are retained. Required xeCJK and Harano Aji dependencies were downloaded as software only; they provide no authority for any reading of Mikami. Dependency archives and fonts are not included in the deliverable.

The first current xeCJK archive required a newer LaTeX kernel; it was superseded by the compatible frozen TeX Live 2024 archive.

- xeCJK: https://ctan.math.illinois.edu/systems/texlive/tlnet/archive/xecjk.tar.xz
  - SHA-256: `d393331e0d2536fc6125d253333085f9bd673abd30daf08ad220b687b3e647b3`; 245112 bytes. XeLaTeX Japanese typesetting dependency; no book reading derived from it.
- Harano Aji fonts: https://ctan.math.illinois.edu/systems/texlive/tlnet/archive/haranoaji.tar.xz
  - SHA-256: `e9410a8fe32dde7421fb8e4ae46f4e7aa58fe2a487fdb5c2e268ed622c14252b`; 26259784 bytes. Required Mincho and Gothic fonts for the Japanese reader.
- xeCJK (TeX Live 2024 frozen archive): https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2024/tlnet-final/archive/xecjk.tar.xz
  - SHA-256: `3975a09d07169e9c2c3e66b85990a76de6879e635bf428ddfee17118233a2bd4`; 221848 bytes. Version compatible with the installed LaTeX 2024-11-01 / expl3 2025-01-18 kernel.
- ctex support (TeX Live 2024 frozen archive): https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2024/tlnet-final/archive/ctex.tar.xz
  - SHA-256: `2d8e9bf9ffa0fe0588caf425f2cb8cef3d642b99d7ca54e8fd56feae7ab48f98`; 130984 bytes. ctexhook dependency of xeCJK.
