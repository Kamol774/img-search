# Image Search System

A vector-based image similarity search system using Weaviate and img2vec-neural.

## Overview

This project is an image search system that converts images into vectors to find similar images. It uses the Weaviate vector database and a ResNet50-based image embedding model.

## Features

- **Image Indexing**: Store images from the `images_to_index` folder in a vector database
- **Image Search**: Find the most similar images to a query image

## Prerequisites

- Python 3.8 or higher
- Docker and Docker Compose
- pip

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd img-search-mock
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. Install required packages:
```bash
pip install -r requirements.txt
```

4. Start Weaviate services:
```bash
docker-compose up -d
```

Wait a few seconds for Weaviate to fully start.

## Usage

### 1. Image Indexing

Place the images you want to search in the `images_to_index` folder and run the indexing script:

```bash
python indexer.py
```

Upon successful execution, you will see a message like:
```
Indexed X images
```

### 2. Image Search

Search for images similar to a query image:

```bash
python main.py
```

You can specify the image path to search for in the `main.py` file:

```python
query_image_path = "./img_to_query.jpg"  # or another image path
```

The search results will display the filename of the most similar image.

## Project Structure

```
img-search-mock/
├── docker-compose.yml      # Weaviate and img2vec-neural service configuration
├── indexer.py              # Image indexing script
├── main.py                 # Image search script
├── images_to_index/        # Folder containing images to index
├── img_to_query.jpg        # Example query image
├── img_to_query_1.webp     # Example query image
├── requirements.txt        # Python package dependencies
└── README.md              # This file
```

## Key Files

### `indexer.py`
- Creates an "Images" collection in Weaviate
- Reads all images from the `images_to_index` folder and encodes them to base64
- Stores each image in the vector database

### `main.py`
- Encodes the query image
- Searches for the most similar image in Weaviate
- Displays search results

### `docker-compose.yml`
- Weaviate server (port 8080)
- img2vec-neural service (ResNet50-based image vectorization)

## Tech Stack

- **Weaviate**: Vector database
- **img2vec-neural**: ResNet50-based image embedding model
- **Python**: Main programming language

## Troubleshooting

### Weaviate Connection Error
Check if Docker services are running:
```bash
docker-compose ps
```

To restart services:
```bash
docker-compose restart
```

### Module Not Found
Make sure the virtual environment is activated and install required packages:
```bash
pip install weaviate-client
```

## License

This project is licensed under the MIT License.
