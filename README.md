# Histogram Equalization - Image Contrast Enhancement

A Python implementation of histogram equalization algorithm for improving image contrast. This project demonstrates the complete process from computing histograms to applying cumulative distribution function (CDF) transformation, all implemented from scratch without using built-in equalization functions.

## 📋 Description

This program reads a grayscale (or converts color) image, computes its histogram, applies histogram equalization to enhance contrast, and visualizes the entire transformation process. The implementation includes:

- Manual histogram calculation
- Cumulative Distribution Function (CDF) computation
- Intensity transformation mapping
- Comprehensive visualization of before/after results

## ✨ Features

- 🎯 **Custom Implementation** - No built-in equalization functions used
- 📊 **Detailed Visualization** - Shows original/processed images and their histograms
- 📈 **Transformation Function** - Displays the mapping between input and output intensities
- 🔄 **Automatic Conversion** - Handles both grayscale and color images
- 📉 **Statistical Analysis** - Provides min, max, and mean intensity values
- 💾 **Multiple Outputs** - Saves both visualization and processed image


## 📖 Usage

1. Place your image in the same directory as the script

2. Run the program:
```bash
python main.py
```

3. Enter the filename when prompted:
```
Въведи името на изображението (напр. image.jpg): image_1.jpg
```

4. The program will generate:
   - `histogram_equalization_result.png` - Complete visualization with all plots
   - `histogram_equalization_result_equalized_only.png` - Only the processed image

## 📊 Output Visualization

The program creates a comprehensive 2×3 grid showing:

**Top Row:**
- Original image
- Original histogram
- Transformation function (CDF mapping)

**Bottom Row:**
- Equalized image
- Equalized histogram
- Comparison overlay of both histograms

## 🔬 Algorithm Explanation

The histogram equalization algorithm works in several steps:

1. **Histogram Calculation**: Count the frequency of each intensity level (0-255)

2. **CDF Computation**: Calculate the cumulative distribution function:
   ```
   CDF[i] = Σ(histogram[0] to histogram[i])
   ```

3. **Normalization**: Map CDF values to the full intensity range:
   ```
   new_intensity = ((CDF[i] - CDF_min) / (total_pixels - CDF_min)) × 255
   ```

4. **Transformation**: Apply the mapping to every pixel in the image

This process redistributes intensity values to utilize the full dynamic range, thereby enhancing contrast.

## 🎓 Educational Purpose

This project was created for educational purposes to demonstrate:
- Image processing fundamentals
- Histogram analysis and manipulation
- Contrast enhancement techniques
- Manual implementation of standard algorithms

## 🛠️ Technical Details

- **Language**: Python 3
- **Image Processing**: PIL (Pillow)
- **Numerical Computing**: NumPy
- **Visualization**: Matplotlib
- **Supported Formats**: JPG, PNG, BMP, and other PIL-supported formats

## 📝 Example Results

The algorithm is particularly effective for:
- Underexposed (dark) images
- Overexposed (bright) images
- Low-contrast images
- Medical imaging
- Satellite imagery

## ⚠️ Limitations

- Works best on grayscale images (color images are converted to grayscale)
- May over-enhance images that already have good contrast
- Not suitable for images with bimodal histograms in some cases