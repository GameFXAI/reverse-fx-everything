# Frame sheets

Run from the skill folder with Python 3.10+, NumPy and OpenCV. Paths below are examples. Set the input and destination paths for the current project.

```sh
python -m pip install numpy opencv-python
python scripts/sheets.py clip.mp4 review/source --start 90 --count 60 --contact 120
python scripts/sheets.py clip.mp4 review/pair --start 90 --render cast.mp4 --render-start 0 --count 60 --contact 120
```

Both commands show source frames 90 through 149. In the second, render frame 30 corresponds to source contact 120. Use a fresh directory for each run. Each numbered JPEG reads left to right, then top to bottom. In paired mode the reference sits above the candidate. Yellow marks the contact frame. A completed run writes index.json with inclusive page ranges.

For an already trimmed input, use --source-offset 90 with --start 0 to retain the original labels. --render-start always indexes the candidate file itself. Match frame rates and aspect ratios before comparing. The script does no retiming, stabilization or camera alignment. Check the first frame and a second landmark for compressed clips.

You can also use uint8 .npy arrays in frame, height, width, BGR order. Adjust --width, --cols and --rows to inspect fine details. Check full-size crops at each transition.
