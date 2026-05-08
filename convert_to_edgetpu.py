import platform
import sys
from ultralytics import YOLO


def is_supported_edgetpu_export_platform() -> bool:
    system = platform.system().lower()
    machine = platform.machine().lower()

    is_linux = system == "linux"
    is_arm64 = machine in {"aarch64", "arm64"}

    return is_linux and not is_arm64


def main() -> None:
    if not is_supported_edgetpu_export_platform():
        system = platform.system()
        machine = platform.machine()

        raise SystemExit(
            "Edge TPU export is only supported by Ultralytics on non-aarch64 Linux.\n\n"
            f"Current platform: {system} {machine}\n\n"
            "You are likely running this on macOS or an ARM-based Raspberry Pi, which cannot "
            "perform the Edge TPU export step directly.\n\n"
            "Recommended fixes:\n"
            "1. Export/compile the Edge TPU model on an x86_64 Linux machine or VM.\n"
            "2. Copy the exported Edge TPU model to the Raspberry Pi for inference.\n"
            "3. If you do not specifically need Coral Edge TPU acceleration, export to NCNN instead:\n"
            '   model.export(format="ncnn")\n'
        )

    model = YOLO("yolo26n.pt")

    exported_model_path = model.export(format="edgetpu", int8=True)

    print(f"Exported Edge TPU model: {exported_model_path}")


if __name__ == "__main__":
    main()

