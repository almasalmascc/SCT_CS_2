from PIL import Image
import numpy as np

def encrypt_decrypt_image(input_path, output_path, key):
    """
    Encrypts or decrypts an image using a simple XOR cipher.

    Args:
        input_path (str): The path to the input image.
        output_path (str): The path to save the processed image.
        key (int): The integer key for encryption/decryption (0-255).
    """
    try:
        # 1. Open the image
        image = Image.open(input_path)
        
        # 2. Convert the image to a NumPy array for mathematical operations
        # The array will have dimensions (height, width, color_channels)
        image_data = np.array(image, dtype=np.uint8)
        
        # 3. Apply the XOR operation with the key to each pixel value
        # NumPy's broadcasting applies this to every R, G, and B value efficiently.
        processed_data = image_data ^ key
        
        # 4. Create a new image from the processed NumPy array
        processed_image = Image.fromarray(processed_data)
        
        # 5. Save the new image
        processed_image.save(output_path)
        
        print(f"✅ Success! Image saved to {output_path}")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_path}' was not found.")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

# --- Main part of the program to interact with the user ---
if __name__ == "__main__":
    print("--- Simple Image Encryptor/Decryptor ---")
    
    while True:
        mode = input("Do you want to (e)ncrypt or (d)ecrypt the image? (q to quit): ").lower()
        
        if mode == 'q':
            print("Goodbye!")
            break
            
        if mode not in ['e', 'd']:
            print("Invalid choice. Please enter 'e' or 'd'.")
            continue

        try:
            in_path = input("Enter the path of the input image (e.g., photo.png): ")
            out_path = input("Enter the path for the output image (e.g., encrypted_photo.png): ")
            
            # Get and validate the key
            secret_key = int(input("Enter your secret key (a number between 0 and 255): "))
            if not 0 <= secret_key <= 255:
                print("❌ Error: The key must be between 0 and 255.")
                continue

            # The function is the same for both modes because XOR is its own inverse
            encrypt_decrypt_image(in_path, out_path, secret_key)
            
        except ValueError:
            print("❌ Error: The key must be a whole number.")
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")