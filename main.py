import weaviate

from indexer import encode_image


def main():
    client = weaviate.connect_to_local()

    # query_image_path = "./img_to_query.jpg"
    query_image_path = "./img_to_query_1.webp"

    try: 
        image_collection = client.collections.get("Images")
        response = image_collection.query.near_image(
            near_image=encode_image(query_image_path),
            limit=1,
            return_properties=["filename"],
        )

        print("\nMost similar image:")
        most_similar_image = response.objects[0]
        print(f"     - {most_similar_image.properties['filename']} is the most similar")

    finally:
        client.close()


if __name__ == "__main__":
    main()