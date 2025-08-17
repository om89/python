import pyperclip
import keyboard
import time

def process_file(file_path):
    try:
        # Read all lines from the file with explicit UTF-8 encoding
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            if not lines:
                print("Error: File is empty!")
                return

        # Remove trailing newlines
        lines = [line.strip() for line in lines]
        total_lines = len(lines)

        # Iterate through each line
        for i, line in enumerate(lines):
            pyperclip.copy(line)
            print(f"Copied line {i+1} of {total_lines}: {line}")
            print("Press Ctrl+V to continue to the next line (or Ctrl+C to stop)...")
            try:
                keyboard.wait('ctrl+v')
                time.sleep(0.1)  # Small delay for clipboard stability
            except KeyboardInterrupt:
                print("\nStopped by user (Ctrl+C).")
                return

        print("Finished processing all lines in the file.")

    except FileNotFoundError:
        print("Error: File not found! Please check the file path.")
    except UnicodeDecodeError:
        print("Error: File is not a valid text file or has encoding issues.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    print("Copy first line, after Ctr+V will copy next line")
    file_path = input("Enter the path to your text file: ")
    process_file(file_path)
