import replicate

def predict(image):
    output = replicate.run(
        "fofr/controlnet-lineart:a9758cb0e16f39852e2d3d7ad8e6d70f7f9113caa2ee4a8a9f3e9b481968c49d",
        input={
            "image": image,
            "prompt": "Convert this image into a clean, high-resolution black and white line drawing suitable for adult-style coloring books. Ensure faces are easily recognisable with accurate, expressive details. Retain meaningful background elements for rich, immersive coloring. Avoid heavy shading or solid fills — keep lines crisp and open for creativity."
        }
    )
    return output