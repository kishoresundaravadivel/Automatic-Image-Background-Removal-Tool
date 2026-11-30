# Automatic Image Background Removal Tool

An AI-powered Python project that removes the background from an image and saves the result as a PNG with a transparent background.

## Features

- Remove the background from an image automatically
- Use a local image file as input
- Save the processed image as a transparent PNG
- Run the project from the command line
- Includes a Google Colab notebook for experimentation

## Technologies

- Python
- [rembg](https://github.com/danielgatis/rembg) — background removal
- [Pillow](https://python-pillow.org/) — image handling

## Project Files

- `app.py` — standalone Python script
- `requirements.txt` — Python dependencies
- `*.ipynb` — Google Colab notebook

## Setup and Usage

### 1. Clone the repository

```bash
git clone https://github.com/kishoresundaravadivel/Automatic-Image-Background-Removal-Tool.git
cd Automatic-Image-Background-Removal-Tool
```

### 2. Install the dependencies

It is recommended to use a Python virtual environment.

```bash
python -m venv .venv
```

Activate it:

- Windows: `.venv\\Scripts\\activate`
- macOS/Linux: `source .venv/bin/activate`

Then install the required packages:

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python app.py
```

When prompted, enter the path to your input image and the output PNG file name. For example:

- Input: `photo.jpg`
- Output: `photo_no_background.png`

The processed image is saved as a PNG with a transparent background.

## Application Screenshots

### Screenshot 1

![Application screenshot 1](Screenshot%202026-11-30%20182416.png)

### Screenshot 2

![Application screenshot 2](Screenshot%202026-11-30%20183019.png)

## Project Scope

This project focuses on **background removal only**. It does not generate new images.

## Project Status

Student hackathon project — under development.

## Team

Developed as a student hackathon project.
