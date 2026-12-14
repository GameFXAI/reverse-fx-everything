"""Make paired, consecutively numbered shot sheets from videos or NumPy BGR arrays."""
import argparse
import json
from pathlib import Path
import cv2 as cv
import numpy as np


def frames(path, first, count):
    if path.suffix.lower() == ".npy":
        data = np.load(path, mmap_mode="r", allow_pickle=False)
        if data.dtype != np.uint8 or data.ndim != 4 or data.shape[3] != 3:
            raise ValueError(f"{path} requires uint8 [frame, height, width, BGR]")
        if first + count > len(data):
            raise ValueError(f"{path} ends at {len(data)-1}")
        yield from data[first:first+count]
        return
    video = cv.VideoCapture(str(path))
    try:
        if not video.isOpened():
            raise ValueError(f"Cannot open {path}")
        if first and (not video.set(cv.CAP_PROP_POS_FRAMES, first) or
                      abs(video.get(cv.CAP_PROP_POS_FRAMES) - first) > 0.5):
            raise ValueError(f"Cannot seek {path} to {first}")
        for index in range(first, first+count):
            ok, frame = video.read()
            if not ok:
                raise ValueError(f"{path} failed at frame {index}")
            yield frame
    finally:
        video.release()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--render", type=Path)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--render-start", type=int, default=0)
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--contact", type=int)
    parser.add_argument("--source-offset", type=int, default=0)
    parser.add_argument("--width", type=int, default=240)
    parser.add_argument("--cols", type=int, default=5)
    parser.add_argument("--rows", type=int, default=4)
    a = parser.parse_args()
    if min(a.start,a.render_start) < 0 or min(a.count,a.cols,a.rows) < 1 or a.width < 144:
        parser.error("Use nonnegative starts, positive sizes and width >= 144")
    source = frames(a.reference, a.start, a.count)
    candidate = frames(a.render, a.render_start, a.count) if a.render else None
    size = a.cols*a.rows
    manifest = {k:str(v) if isinstance(v,Path) else v for k,v in vars(a).items()}
    manifest["pages"] = []
    a.output.mkdir(parents=True,exist_ok=False)
    for i, original in enumerate(source):
        views = [original] if candidate is None else [original,next(candidate)]
        if i == 0:
            height = round(a.width*original.shape[0]/original.shape[1])
            block = 24+len(views)*height
            manifest["source_shape"] = original.shape
        idx = i+a.start+a.source_offset
        if i%size == 0:
            first = idx
            canvas = np.full((block*a.rows,a.width*a.cols,3),18,np.uint8)
        y,x = divmod(i%size,a.cols)
        y *= block
        x *= a.width
        label = f"F{idx}"
        if a.contact is not None:
            label += f"  {idx-a.contact:+d}"
        color = (54,202,255) if idx == a.contact else (215,215,215)
        cv.putText(canvas,label,(x+4,y+17),cv.FONT_HERSHEY_SIMPLEX,.45,color,1,cv.LINE_AA)
        for j,img in enumerate(views):
            if abs(img.shape[1]/img.shape[0]-original.shape[1]/original.shape[0]) > .01:
                raise ValueError("Different aspect ratios. Register the views before comparing.")
            top = y+24+j*height
            canvas[top:top+height,x:x+a.width] = cv.resize(img,(a.width,height),interpolation=cv.INTER_AREA)
        if (i+1)%size == 0 or i+1 == a.count:
            name = f"frames-{first:06d}-{idx:06d}.jpg"
            if not cv.imwrite(str(a.output/name),canvas[:y+block],[cv.IMWRITE_JPEG_QUALITY,96]):
                raise OSError(name)
            manifest["pages"].append([name,first,idx])
    (a.output/"index.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
    print(f"{len(manifest['pages'])} sheets, {a.count} consecutive frames in {a.output}")


if __name__ == "__main__":
    main()
