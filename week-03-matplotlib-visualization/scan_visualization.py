import numpy as np
import matplotlib.pyplot as plt

xray_slice = np.array([
    [100, 120, 140, 150, 145, 130, 115, 95],
    [130, 600, 950, 1100, 1050, 900, 580, 120],
    [160, 980, 2400, 3100, 3050, 2350, 920, 150],
    [180, 1150, 3200, 4095, 3980, 3150, 1100, 170],
    [175, 1120, 3150, 4020, 3900, 3080, 1080, 165],
    [155, 940, 2300, 2950, 2900, 2250, 890, 145],
    [125, 570, 910, 1020, 990, 870, 550, 115],
    [95, 115, 135, 145, 140, 125, 110, 90],
], dtype=np.float32)


def normalise_scan(image: np.ndarray) -> np.ndarray:
    minImage = image.min()
    maxImage = image.max()
    total = (image - minImage) / (maxImage - minImage)

    return total

def plot_scan_analysis(raw_image: np.ndarray, norm_image: np.ndarray) -> None:
    fig, axes = plt.subplots(1, 4, figsize=(15, 4))
    #RAW X-Ray
    raw_plot = axes[0].imshow(raw_image, cmap = "gray")
    axes[0].set_title("RAW 12-Bit X-RAY")
    fig.colorbar(raw_plot, ax = axes[0])

    #Normalised Xray
    norm_plot = axes[1].imshow(norm_image, cmap = "gray")
    axes[1].set_title("Normalized Scan [0-1]")
    fig.colorbar(norm_plot, ax = axes[1])

    #Pixel Histogram
    axes[2].hist(raw_image.flatten(), bins = 15, color = "steelblue", edgecolor = "black" )
    axes[2].set_title("Intensity Distribution")
    axes[2].set_xlabel("Pixel Intensity")
    axes[2].set_ylabel("Pixel Count")

    #Displaying
    plt.tight_layout()
    plt.savefig("week-03-matplotlib-visualization/scan_fig")
    plt.show()


plot_scan_analysis(xray_slice, norm_image= normalise_scan(xray_slice))