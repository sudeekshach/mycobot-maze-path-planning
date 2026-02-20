import cv2

def crop_image(image, margins):
    """
    Crops an image by removing specified margins from each edge.

    :param image: Input image to crop.
    :param margins: Dictionary with keys 'top', 'bottom', 'left', 'right' specifying the margins.
    """
    height, width = image.shape[:2]
    start_x = margins['left']
    start_y = margins['top']
    end_x = width - margins['right']
    end_y = height - margins['bottom']

    if start_x >= end_x or start_y >= end_y:
        raise ValueError("Margins are too large, resulting in a negative or zero crop dimension.")

    cropped_image = image[start_y:end_y, start_x:end_x]
    return cropped_image

def main():
    try:
        cap = cv2.VideoCapture(0)  # 0 is usually the default ID for the built-in webcam
        if not cap.isOpened():
            raise IOError("Cannot open webcam")

        # Define the margins for cropping (Find Manually)
        margins = {
            'top': 285,    # Margin from the top edge
            'bottom': 150, # Margin from the bottom edge
            'left': 655,   # Margin from the left edge
            'right': 620   # Margin from the right edge
        }

        while True:
            # Capture the Image
            ret, frame = cap.read()
            if not ret:
                raise IOError("Failed to capture image from webcam")

             # Crop the image
            cropped_image = crop_image(frame, margins)

            # Display the live feed
            cv2.imshow("Cropped Image", cropped_image)

            # If q is pressed, save image and then exit.
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                output_path = 'cropped_maze.png'
                cv2.imwrite(output_path, cropped_image)
                print(f"Cropped image saved to {output_path}")
                break
        
        cap.release()
        cv2.destroyAllWindows()
    except IOError as e:
        print(e)
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()
