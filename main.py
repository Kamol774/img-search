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
            limit=2,
            return_properties=["filename"],
            return_metadata=["distance", "certainty"],
        )

        print("\nMost similar image:")
        for obj in response.objects:
            print(f"   {obj.properties['filename']} (distance: {obj.metadata.distance}  certainty: {obj.metadata.certainty})")

    finally:
        client.close()


if __name__ == "__main__":
    main()