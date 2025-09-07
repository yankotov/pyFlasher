import sys
import os
import pylink


# Settings for STM32 (u can edit for your chip)
MCU = "STM32F103C8"
SPEED = 4000  # kHz
BASE_ADDR = 0x08000000  # STM32 flash address


def flash_firmware(firmware_path):
    if not os.path.exists(firmware_path):
        print(f"[ERROR] File {firmware_path} doesn't exist.")
        return

    jlink = pylink.JLink()
    try:
        jlink.open()
        jlink.set_tif(pylink.enums.JLinkInterfaces.SWD)
        jlink.connect(MCU, SPEED)

        print(f"[INFO] Flashing {firmware_path}...")

        # HEX or BIN?
        if firmware_path.lower().endswith(".hex"):
            jlink.flash_file(firmware_path, 0)
        elif firmware_path.lower().endswith(".bin"):
            jlink.flash_file(firmware_path, BASE_ADDR)
        else:
            print("[ERROR] Only .hex or .bin files are supported.")
            return

        # Rebooting MCU
        jlink.reset()
        print("[SUCCESS] Good! MCU reloaded.")

    except Exception as e:
        print("[ERROR]:", e)
    finally:
        jlink.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} firmware.hex|firmware.bin")
        sys.exit(1)

    firmware = sys.argv[1]
    flash_firmware(firmware)
