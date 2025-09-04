# Landsat Image Processing with PCA

This project involves processing Landsat images using a pipeline that scales pixel values, applies PCA to reduce dimensions, and visualizes the results. The goal is to transform data from multiple wavelength bands into a single image channel.

## Project Structure

- **image_compression_PCA.py**: Python code containing the code for loading, processing, and analyzing Landsat images.
- **landsat_images**: Directory including the 5 images to process

## Task Overview

1. **Image Loading and Display**:
   - Load and display 5 Landsat images from different wavelength bands.
   - Display each image with its filename as the title for reference.

2. **Pipeline for Scaling and PCA**:
   - Set up a pipeline to scale pixel values linearly between 0 and 1.
   - Apply PCA to combine 5 wavelength images into a single channel.

3. **Data Analysis**:
   - Report the number of features and samples.
   - Retrieve and display PCA directions.
   - Compute the explained variance ratio for the single-channel PCA image.

4. **Pixel and Image Display**:
   - Output the value of the last pixel in the PCA-transformed image.
   - Display the new single-channel image.

## Requirements

To run this notebook, install the following Python packages:

```bash
pip install numpy pandas scikit-learn statsmodels Pillow plotly
```

## Instructions

1. **Open the Script**: Make sure you have Python 3.10+ installed and the required packages (`scikit-learn`, etc.).
2. **Run the Analysis**:
   - From the terminal, navigate to the project folder.
   - Execute the script:
     ```bash
     python image_processing_PCA.py
     ```


## Questions Answered

- What are the number of features and samples in the dataset?
- What are the PCA directions, and what variance is explained by the single-channel image?
- What is the value of the last pixel in the processed image?

## License

This project is provided for educational purposes.