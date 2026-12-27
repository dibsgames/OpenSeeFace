import re
import sys
import os
import cv2
import numpy as np
import time
import traceback
import gc

class VideoReader():
    def __init__(self, capture, camera=False):
        if os.name == 'nt' and camera:
            self.cap = cv2.VideoCapture(capture, cv2.CAP_DSHOW)
        else:
            self.cap = cv2.VideoCapture(capture)
        if self.cap is None:
            print("The video source cannot be opened")
            sys.exit(0)
        self.name = str(capture)
    def is_open(self):
        return self.cap.isOpened()
    def is_ready(self):
        return True
    def read(self):
        return self.cap.read()
    def close(self):
        self.cap.release()

class OpenCVReader(VideoReader):
    def __init__(self, capture, width, height, fps):
        self.device = None
        self.width = width
        self.height = height
        self.fps = fps
        self.name = str(capture)
        super(OpenCVReader, self).__init__(capture, camera=True)
        self.cap.set(3, width)
        self.cap.set(4, height)
        self.cap.set(38, 1)
    def is_open(self):
        return super(OpenCVReader, self).is_open()
    def is_ready(self):
        return super(OpenCVReader, self).is_ready()
    def read(self):
        return super(OpenCVReader, self).read()
    def close(self):
        super(OpenCVReader, self).close()

class V4L2Reader(OpenCVReader):
    def __init__(self, capture, width, height, fps, dformat):
        self.cap = cv2.VideoCapture(capture, cv2.CAP_V4L2)
        if dformat:
            fourcc = cv2.VideoWriter.fourcc(*dformat)
            self.cap.set(6, fourcc)
        self.device = None
        self.width = width
        self.height = height
        self.fps = fps
        self.name = str(capture)
        self.cap.set(3, width)
        self.cap.set(4, height)
        self.cap.set(38, 1)
        self.cap.set(5, fps)
    def is_open(self):
        return super(V4L2Reader, self).is_open()
    def is_ready(self):
        return super(V4L2Reader, self).is_ready()
    def read(self):
        return super(V4L2Reader, self).read()
    def close(self):
        super(V4L2Reader, self).close()

def try_int(s):
    try:
        return int(s)
    except:
        return None

class InputReader:
    def __init__(self, capture, raw_rgb, width, height, fps, dcap=None):
        if raw_rgb or capture not in {str(i) for i in range(16)}:
            raise ValueError("A local camera index is required")
        self.name = str(capture)
        if sys.platform == 'linux' and dcap:
            self.reader = V4L2Reader(int(capture), width, height, fps, dcap)
        else:
            self.reader = OpenCVReader(int(capture), width, height, fps)
        if not self.reader.is_open():
            self.reader.close()
            raise RuntimeError("Unable to open local camera")

    def is_open(self):
        return self.reader.is_open()
    def is_ready(self):
        return self.reader.is_ready()
    def read(self):
        return self.reader.read()
    def close(self):
        self.reader.close()
