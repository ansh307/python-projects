import cv2
import numpy as np
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

class SketchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Image Sketch Customization")
        self.root.geometry("1200x800")  # Increased width to fit both images

        # Variables to store image and adjustments
        self.original_image = None
        self.sketch_image = None
        self.intensity = 0.5
        self.blur_radius = 111
        self.contrast = 1.0
        self.brightness = 0
        self.invert_colors = False
        self.sharpness = 1.0

        # Create UI Elements
        self.create_widgets()

    def create_widgets(self):
        # Load image button
        self.load_button = Button(self.root, text="Load Image", command=self.load_image)
        self.load_button.pack(pady=10)

        # Slider for Sketch Intensity
        self.intensity_slider = Scale(self.root, from_=0, to=1, resolution=0.01, orient=HORIZONTAL,
                                      label="Sketch Intensity", command=self.update_sketch)
        self.intensity_slider.set(self.intensity)
        self.intensity_slider.pack(pady=10)

        # Slider for Sketch Blur Radius
        self.blur_slider = Scale(self.root, from_=1, to=50, orient=HORIZONTAL, label="Sketch Blur Radius",
                                 command=self.update_sketch)
        self.blur_slider.set(self.blur_radius)
        self.blur_slider.pack(pady=10)

        # Slider for Contrast
        self.contrast_slider = Scale(self.root, from_=0.1, to=3.0, resolution=0.1, orient=HORIZONTAL, label="Contrast",
                                     command=self.update_sketch)
        self.contrast_slider.set(self.contrast)
        self.contrast_slider.pack(pady=10)

        # Slider for Brightness
        self.brightness_slider = Scale(self.root, from_=-100, to=100, orient=HORIZONTAL, label="Brightness",
                                       command=self.update_sketch)
        self.brightness_slider.set(self.brightness)
        self.brightness_slider.pack(pady=10)

        # Checkbox for Invert Sketch Colors
        self.invert_check = Checkbutton(self.root, text="Invert Sketch Colors", command=self.toggle_invert)
        self.invert_check.pack(pady=10)

        # Slider for Sharpening
        self.sharpness_slider = Scale(self.root, from_=0, to=5, resolution=0.1, orient=HORIZONTAL, label="Sharpening",
                                      command=self.update_sketch)
        self.sharpness_slider.set(self.sharpness)
        self.sharpness_slider.pack(pady=10)

        # Create a frame for the original and adjusted images
        self.frame = Frame(self.root)
        self.frame.pack(pady=20)

        # Label to display the original image
        self.original_label = Label(self.frame)
        self.original_label.pack(side=LEFT, padx=20)

        # Label to display the adjusted sketch
        self.sketch_label = Label(self.frame)
        self.sketch_label.pack(side=LEFT, padx=20)

    def load_image(self):
        # Open file dialog to choose an image
        file_path = filedialog.askopenfilename(title="Select Image", filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])

        if file_path:
            # Read the image
            self.original_image = cv2.imread(file_path)
            self.original_image = cv2.cvtColor(self.original_image, cv2.COLOR_BGR2RGB)

            # Display the original image
            self.display_original_image()

            # Create initial sketch
            self.create_sketch()

    def create_sketch(self):
        if self.original_image is not None:
            # Convert the image to grayscale
            gray_image = cv2.cvtColor(self.original_image, cv2.COLOR_RGB2GRAY)

            # Invert the grayscale image
            inverted_image = 255 - gray_image

            # Apply Gaussian blur with a valid odd radius
            valid_blur_radius = self.ensure_odd(self.blur_radius)
            blurred_image = cv2.GaussianBlur(inverted_image, (valid_blur_radius, valid_blur_radius), 0)

            # Create the sketch
            self.sketch_image = cv2.divide(gray_image, 255 - blurred_image, scale=256)

            # Convert the sketch to RGB (3 channels)
            self.sketch_image = cv2.cvtColor(self.sketch_image, cv2.COLOR_GRAY2RGB)

            # Ensure the sketch and original images are the same size
            self.sketch_image = cv2.resize(self.sketch_image, (self.original_image.shape[1], self.original_image.shape[0]))

            # Adjust Contrast and Brightness
            self.adjust_contrast_brightness()

            # Apply intensity control and optional color inversion
            self.adjust_sketch(self.intensity)

            # Apply sharpening if required
            self.apply_sharpening()

    def ensure_odd(self, value):
        """Ensure the blur radius is an odd number."""
        if value % 2 == 0:
            value += 1  # Make it odd if it's even
        return value

    def adjust_contrast_brightness(self):
        # Adjust contrast and brightness
        self.original_image = cv2.convertScaleAbs(self.original_image, alpha=self.contrast, beta=self.brightness)

    def apply_sharpening(self):
        if self.sharpness > 1.0:
            # Kernel for sharpening
            kernel = np.array([[-1, -1, -1], [-1, 9 + self.sharpness, -1], [-1, -1, -1]])
            self.sketch_image = cv2.filter2D(self.sketch_image, -1, kernel)

    def adjust_sketch(self, intensity):
        if self.sketch_image is not None:
            # Adjust the sketch intensity by blending with the original image
            adjusted_sketch = cv2.addWeighted(self.original_image, 1 - intensity, self.sketch_image, intensity, 0)

            # Invert sketch colors if selected
            if self.invert_colors:
                adjusted_sketch = cv2.bitwise_not(adjusted_sketch)

            # Display the adjusted sketch
            self.display_sketch_image(adjusted_sketch)

    def display_original_image(self):
        # Convert the image to a format Tkinter can display
        img_pil = Image.fromarray(self.original_image)
        img_tk = ImageTk.PhotoImage(img_pil)

        # Update the image in the label widget
        self.original_label.config(image=img_tk)
        self.original_label.image = img_tk

    def display_sketch_image(self, img):
        # Convert the adjusted image to a format Tkinter can display
        img_pil = Image.fromarray(img)
        img_tk = ImageTk.PhotoImage(img_pil)

        # Update the image in the label widget
        self.sketch_label.config(image=img_tk)
        self.sketch_label.image = img_tk

    def update_sketch(self, val):
        # Update the adjustments and re-adjust the sketch
        self.intensity = self.intensity_slider.get()
        self.blur_radius = self.blur_slider.get()
        self.contrast = self.contrast_slider.get()
        self.brightness = self.brightness_slider.get()
        self.sharpness = self.sharpness_slider.get()
        self.create_sketch()

    def toggle_invert(self):
        # Toggle invert colors
        self.invert_colors = not self.invert_colors
        self.create_sketch()

if __name__ == "__main__":
    # Create the Tkinter window
    root = Tk()

    # Create the SketchApp instance
    app = SketchApp(root)

    # Start the Tkinter event loop
    root.mainloop()
