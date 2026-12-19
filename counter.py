"""Gali Signal: bay occupancy counter (proof of concept).

Counts how many painted bays are occupied RIGHT NOW by comparing each bay
region with a reference photo of the empty lane. It counts the current state,
not entries and exits, so errors cannot build up. Only the number is sent;
no image leaves the device.

Usage:
  python camera/counter.py --empty empty.jpg --frame now.jpg
  python camera/counter.py --empty empty.jpg --camera 0 --post https://example.com/api/lane/3

Not field-tested. Thresholds need tuning per lane, lighting and camera angle.
"""
import argparse, json, time, urllib.request
import cv2

def load_bays(path):
    with open(path) as f:
        return json.load(f)["bays"]          # [{"id":1,"x":10,"y":20,"w":80,"h":120}, ...]

def occupied(empty, frame, bay, threshold):
    x, y, w, h = bay["x"], bay["y"], bay["w"], bay["h"]
    a = cv2.cvtColor(empty[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
    b = cv2.cvtColor(frame[y:y+h, x:x+w], cv2.COLOR_BGR2GRAY)
    diff = cv2.absdiff(cv2.GaussianBlur(a, (7, 7), 0), cv2.GaussianBlur(b, (7, 7), 0))
    return float((diff > 35).mean()) > threshold   # share of changed pixels

def count(empty, frame, bays, threshold):
    flags = [occupied(empty, frame, b, threshold) for b in bays]
    return {"total": len(bays), "occupied": sum(flags), "free": len(bays) - sum(flags),
            "bays": {b["id"]: f for b, f in zip(bays, flags)}, "ts": int(time.time())}

def post(url, payload):
    req = urllib.request.Request(url, json.dumps(payload).encode(), {"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=5)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--empty", required=True, help="photo of the empty lane")
    p.add_argument("--frame", help="photo to analyse")
    p.add_argument("--camera", type=int, help="camera index for live mode")
    p.add_argument("--bays", default="camera/bays.json")
    p.add_argument("--threshold", type=float, default=0.25)
    p.add_argument("--post", help="URL to POST the count to")
    p.add_argument("--every", type=float, default=2.0, help="seconds between readings in live mode")
    a = p.parse_args()
    empty, bays = cv2.imread(a.empty), load_bays(a.bays)
    if a.frame:
        print(json.dumps(count(empty, cv2.imread(a.frame), bays, a.threshold), indent=2))
    else:
        cap = cv2.VideoCapture(a.camera or 0)
        while True:
            ok, frame = cap.read()
            if ok:
                r = count(empty, frame, bays, a.threshold)
                print(json.dumps(r))
                if a.post:
                    try: post(a.post, {"lane": 3, "free": r["free"], "ts": r["ts"]})
                    except Exception as e: print("send failed:", e)   # board falls back to arrow if data goes stale
            time.sleep(a.every)
