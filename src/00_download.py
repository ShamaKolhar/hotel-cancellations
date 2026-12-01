import kagglehub
import shutil
from pathlib import Path

path = kagglehub.dataset_download("jessemostipak/hotel-booking-demand")
print("Downloaded to: ", path)

raw_dir = Path("data/raw")
raw_dir.mkdir(parents=True, exist_ok=True)
shutil.copy(Path(path) / "hotel_bookings.csv", raw_dir / "hotel_bookings.csv")
print("Copied to:", raw_dir / "hotel_bookings.csv")