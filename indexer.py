import weaviate
from weaviate.classes.config import Property
import os   


def encode_image(image_path):
    with open(image_path, "rb") as file:
        return base64.b64encode(file.read()).decode("utf-8")


def main():
    client = weaviate.connect_to_local()

    try:
        if client.collections.exists("Images"):
            client.collections.delete("Images")
            
        client.collections.create(
            name="Images",
            properties=[
                Property(
                    name="filename",
                    data_type=weaviate.DataType.TEXT,
                ),
                Property(
                    name="image",
                    data_type=weaviate.DataType.BLOB,
                ),
             ],
             vector_config=Configure.Vectors.img2vec_neural(image_fields=["image"]),
        )

        image_collection = client.collections.get("Images")

        image_folder = "./images-to-index"
        for filename in os.listdir(image_folder):
            image_path = os.path.join(image_folder, filename)
            image_collection.data.insert(
                {"filename": filename, "image": encode_imageimage_path}
            )

        print(
            f"Indexed {image_collection.aggregate.over_all(total_count=True).total_count} images"
        )


    finally:
        client.close()
