# Virtual-Paint
A touchless virtual painting application that allows users to draw, switch colors, and erase drawings in real time using hand gestures captured by a webcam.

**Features**

Gesture-Based Drawing: Draw on the screen using your index finger.
Color Selection: Switch between different brush colors using hand gestures.
Virtual Eraser: Erase drawings without touching the screen.
Connected Component Erasing: Remove entire connected drawings instead of erasing individual pixels.

**Library Used**

- Python
- OpenCV – Image processing and webcam access.
- MediaPipe – Real-time hand tracking and gesture recognition.
- NumPy – Canvas manipulation and image processing.

**How It Works**

The application uses MediaPipe to detect hand landmarks and track finger positions in real time. Different finger gestures trigger different actions, allowing users to draw, select colors, and erase directly on a virtual canvas.

**What I Learned**

- Real-time hand tracking and gesture recognition.
- Image processing and pixel manipulation with OpenCV.
- Working with NumPy arrays and binary images.
- Connected component labeling to identify and manipulate connected drawings.

**Future Improvements**

- Add more brush styles and drawing tools.
- Implement undo and redo functionality.
- Improve erasing to distinguish individual strokes, even when they intersect.
