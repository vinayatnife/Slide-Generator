# Configuration settings for presentation_ai
import os

ARCH_ENGINE_VERSION = "v4"  # Supported values: "v2" | "v3" | "v4"

# draw.io CLI for diagram rendering — macOS app or Windows exe
DRAWIO_CLI_PATH = (
    "/Applications/draw.io.app/Contents/MacOS/draw.io"  # macOS
    if os.path.exists("/Applications/draw.io.app")
    else r"E:\Slide_Generator\presentation_ai\bin\draw.io\draw.io.exe"  # Windows fallback
)
