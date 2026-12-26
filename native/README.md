# The native raylib

The official binaries of [raylib 6.2](https://github.com/raysan5/raylib/releases/tag/6.2),
as they were published. raylib is under the zlib license: see [LICENSE](LICENSE).

| File                         | From                              | In the package                  |
|------------------------------|-----------------------------------|---------------------------------|
| `linux-x64/libraylib.so`     | `raylib-6.2_linux_amd64.tar.gz`   | `lib/libraylib.so.6.2.0`        |
| `linux-arm64/libraylib.so`   | `raylib-6.2_linux_arm64.tar.gz`   | `lib/libraylib.so.6.2.0`        |
| `windows-x64/raylib.dll`     | `raylib-6.2_win64_msvc16.zip`     | `lib/raylib.dll`                |
| `macos/libraylib.dylib`      | `raylib-6.2_macos.tar.gz`         | `lib/libraylib.6.2.0.dylib` (Intel and ARM) |

SHA-256 of the files:

```text
dd88ac83d96ab7861e5fd2b77c4877cef313b745c5028df8fdabc43e8c8c1b89  linux-x64/libraylib.so
9b665c0427125865eb4adf30b3c717be1f167bb41b517beceb72efdeb8124b6d  linux-arm64/libraylib.so
d0d6830501bcd49a02912c15b24be105245e062ed3fad3ad8e568072027cfa3e  windows-x64/raylib.dll
61180039de7b3ca6f078b22534b0cdf8b5d4e875b719438d5458220e1b8c0d63  macos/libraylib.dylib
```

SHA-256 of the packages, the same that GitHub shows in the release:

```text
586bbc32f3596d439382b1c5dbc6c1c573eb7e1d00fe92be7d4deb116883720d  raylib-6.2_linux_amd64.tar.gz
281f3456c9e11c090442f5c1ca923c2c272c8fe53e6693fcd22f07c52f76da5a  raylib-6.2_linux_arm64.tar.gz
8467b5dd6db4d7ab942f3148a3d30d93be6ed9b2fab88069d177e59604268ebd  raylib-6.2_win64_msvc16.zip
100437734a44d56ed9d2a1c4b249dbfc6d6cc3477a45e306f9f56fe5f1e2b4ef  raylib-6.2_macos.tar.gz
```
