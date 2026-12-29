import pyautogui
import time
import os

def main():
    file_name = input("Enter file name: ").strip()
    num_pages = int(input("Enter number of pages: ").strip())

    script_path = os.path.abspath(__file__)
    script_dir = os.path.dirname(script_path)
    folder_dir = f"{script_dir}\\{file_name}"

    output_folder_input = input("Enter output folder path: ").strip()
    output_folder = output_folder_input if output_folder_input else folder_dir

    delay_input = input("Enter delay between screenshot and arrow key (seconds): [default: 3]: ").strip()
    delay = float(delay_input) if delay_input else 3

    init_delay = 8

    # Create folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)


    print(f"\nStarting in {init_delay} seconds — click on your target window now!")
    time.sleep(init_delay)

    for i in range(1, num_pages + 1):
        # Take screenshot
        screenshot = pyautogui.screenshot()
        file_path = os.path.join(output_folder, f"{file_name} - {i}.png")
        screenshot.save(file_path)
        print(f"Saved: {file_path}")

        # Press right arrow, then wait(skip on last page)
        if i < num_pages:
            pyautogui.press('right')
            time.sleep(delay)
            time.sleep(0.05)
            
    print(f"\nDone! {num_pages} screenshots saved to: {output_folder}")

if __name__ == "__main__":
    main()