# raylib-fire

[raylib](https://www.raylib.com) 6.2 for [Fire](https://github.com/joeCavZero/fire), as a
library of [Axol](https://github.com/joeCavZero/axol). The native raylib comes with it:
there is nothing to compile.

## Installing

In the folder of your project:

```text
axol add --git github:joeCavZero/raylib-fire
```

## The first program

```fire
import("@raylib") as rl;

func main() {
    rl:InitWindow(800, 450, "Axol");
    rl:SetTargetFPS(60);

    while !rl:WindowShouldClose() {
        rl:BeginDrawing();
        rl:ClearBackground(rl:RAYWHITE);
        rl:DrawText("Hello!", 190, 200, 20, rl:DARKGRAY);
        rl:EndDrawing();
    }

    rl:CloseWindow();
}
```

The names are the ones of C, so the
[cheatsheet](https://www.raylib.com/cheatsheet/cheatsheet.html) of raylib is the
documentation of this library too. The editor shows the description of each function.

[`examples/`](examples) has a project for each subject. Run one with `axol run`, in its
folder: [window](examples/window), [movement](examples/movement) (keyboard),
[texture](examples/texture), [camera2d](examples/camera2d), [camera3d](examples/camera3d),
[sound](examples/sound) and [pong](examples/pong), a whole game.

## What changes from C

| In C                                | Here                                                       |
|-------------------------------------|------------------------------------------------------------|
| `(Vector2){ 10, 20 }`               | `rl:Vector2(10, 20)`: the numbers are converted            |
| `FLAG_A \| FLAG_B`                  | `bits:or(rl:FLAG_A, rl:FLAG_B)`, with `import("bits") as bits;`: Fire has no operators for bits |
| `UpdateCamera(&camera, mode)`       | `rl:UpdateCamera(camera, mode)`: the object changes        |
| `DrawLineStrip(points, count, RED)` | `rl:DrawLineStrip(points, rl:RED)`, with a vec of `Vector2` |
| `LoadFileText` and `UnloadFileText` | `rl:LoadFileText(name)` gives a string: nothing to release |
| `NULL`                              | `nil` for a text or an object, `0u` for an address         |
| a field or parameter called `type`  | `type_`: `type` is a reserved word                         |

- **A field takes a value of its type.** Only `T(...)` and the parameters are converted:
  write `rect.x = 5.0`, since `rect.x = 5` is an error in the next call.
- **Objects are shared, not copied.** After `rl:Camera2D(offset, target, 0, 1)`, a change in
  `target` changes the camera.
- **The colors are frozen**, since the whole program shares them: `rl:RED.r = 0b` is an
  error. For a color that changes, make one with `rl:Color(230, 41, 55, 255)`.
- **The other pointers are addresses**, of type `uint`, for the std module
  [`ffi`](https://github.com/joeCavZero/axol/blob/dev/docs/std/ffi.md). `rl:structs` has the
  `ffi:Struct` of each type:

  ```fire
  const colors = rl:LoadImageColors(image);
  const third = ffi:read(colors, rl:structs:Color, 2 * rl:structs:Color.size());
  rl:UnloadImageColors(colors);
  ```

## Two warnings

**The game and the threads share one system thread.** All the threads of Fire run on the
one of the window. Call `threads:yield()` once per frame, or the others never run.
`EndDrawing` stops all of them while it waits for the next frame.

```fire
while !rl:WindowShouldClose() {
    // ...
    rl:EndDrawing();
    threads:yield();
}
```

**What you load, you release.** Nothing is released by itself: call `UnloadTexture`,
`UnloadSound`, `UnloadFont`... before `CloseAudioDevice` and `CloseWindow`.

## Performance

Making an object costs about as much as drawing with it: with Axol 0.1.1, between 5 and
25 µs for a `rl:Rectangle(...)` or for a `rl:DrawTexturePro(...)`, depending on the machine.
A frame at 60 FPS has 16 thousand. So make before the loop what does not change, and in the
loop change the fields of what does:

```fire
const player = rl:Rectangle(0, 0, 40, 40);

while !rl:WindowShouldClose() {
    player.x += 200.0 * rl:GetFrameTime();
    // ...
}
```

`import("@raylib")` takes about 0.1 s, once.

## Systems

| System         | Native library | Tested                                   |
|----------------|----------------|------------------------------------------|
| Linux x86_64   | included       | yes, on Ubuntu 24.04: tests and examples |
| Linux aarch64  | included       | not yet                                  |
| Windows x86_64 | included       | not yet                                  |
| macOS (Intel and ARM) | included | not yet                                 |

On any other system, set `RAYLIB_PATH`.

### Linux needs glibc 2.38

The official raylib for Linux needs **glibc 2.38** or newer, such as the one of Ubuntu
24.04, and `libX11.so.6`. On Ubuntu 22.04, or without them, the import fails and says so.
Compile raylib 6.2 on that system and give its path in the environment variable
`RAYLIB_PATH`, which always wins over the included one:

```text
sudo apt install build-essential git libasound2-dev libx11-dev libxrandr-dev libxi-dev libgl1-mesa-dev libglu1-mesa-dev libxcursor-dev libxinerama-dev libwayland-dev libxkbcommon-dev
git clone --depth 1 --branch 6.2 https://github.com/raysan5/raylib
cd raylib/src
make PLATFORM=PLATFORM_DESKTOP RAYLIB_LIBTYPE=SHARED

RAYLIB_PATH=/path/to/raylib/src/libraylib.so axol run
```

It has to be the version 6.2: with another, functions may be missing or different.

## What is left out

607 of the 619 functions are here. The other 12 can't be called with the `ffi` of Axol:

- **They take a callback**: `SetTraceLogCallback`, `SetLoadFileDataCallback`,
  `SetSaveFileDataCallback`, `SetLoadFileTextCallback`, `SetSaveFileTextCallback`,
  `SetAudioStreamCallback`, `AttachAudioStreamProcessor`, `DetachAudioStreamProcessor`,
  `AttachAudioMixedProcessor`, `DetachAudioMixedProcessor`.
- **They are variadic**: `TraceLog` and `TextFormat`. Join strings with `..` instead.

`raymath.h` and `rlgl.h` are other headers, and are not here.

## Working on the library

```text
axol test                    # no window needed
python3 tools/generate.py    # writes the generated files again
```

`src/library.fire` and `src/memory.fire` are written by hand. The other files of `src/`, and
`tests/structs.fire`, come from `tools/generate.py`: do not edit them. Only who changes the
library needs Python.

### Updating raylib

1. Put the new binaries in `native/`: the real files, not the links of the packages.
   Update `native/README.md` and `native/LICENSE`.
2. Copy `tools/rlparser/output/raylib_api.json`, of the same tag, to `tools/`.
3. Run `python3 tools/generate.py`. It stops at what it can't classify, such as a new
   `char *` that may have to be released: read the C code and add it to the tables at its
   top. Read also what it lists as left out.
4. Change the version in the messages of `src/library.fire` and in this file.
5. Run `axol test` and the examples, and look at them.

## License

raylib is under the zlib license: see [`native/LICENSE`](native/LICENSE).
