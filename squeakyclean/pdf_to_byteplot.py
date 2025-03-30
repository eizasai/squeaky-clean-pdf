import numpy as np
import matplotlib.pyplot as plt

def pdf_to_byteplot(pdf_path):
    # Read PDF as binary data
    with open(pdf_path, "rb") as f:
        byte_data = f.read()
    
    # Convert bytes to a NumPy array of values 0-255
    byte_values = np.frombuffer(byte_data, dtype=np.uint8)
    
    # Determine a suitable width for reshaping (e.g., 256 pixels wide)
    width = 256
    padded_length = (len(byte_values) + width - 1) // width * width  # Round up to multiple of width
    padded_data = np.pad(byte_values, (0, padded_length - len(byte_values)), mode='constant', constant_values=0)

    # Reshape into a 2D array
    img_byteplot = padded_data.reshape(-1, width)
    
    # Plot the byteplot
    plt.figure(figsize=(10, 6))
    plt.imshow(img_byteplot, cmap="gray", vmin=0, vmax=255)
    plt.axis("off")
    plt.savefig("squeakyclean\\cached_files\\pdf_to_byte_plot.png", bbox_inches="tight", dpi=300)
    # return "VirusShare_3091197f7d3d90957d226f027646afc9_byteplot.png"
    return "squeakyclean\\cached_files\\pdf_to_byte_plot.png"
