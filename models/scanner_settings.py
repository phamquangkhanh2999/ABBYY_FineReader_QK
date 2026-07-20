from dataclasses import dataclass

@dataclass
class ScannerSettings:
    device_id: str = ""
    dpi: int = 300
    color_mode: str = "Color" # "Color", "Grayscale", "BlackAndWhite"
    paper_size: str = "A4"
    duplex: bool = False
    brightness: int = 0
    contrast: int = 0
    pages_to_scan: int = 1 # Number of pages to scan (-1 for all in ADF)
