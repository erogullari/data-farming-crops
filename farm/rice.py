"""Rice: pirinç sınıfı."""
from farm.crop import Crop


class Rice(Crop):
    """Bir pirinç ekinini temsil eder."""

    def water(self):
        """Sular ve 5 tane ekler."""
        self.grains += 5

    def transplant(self):
        """Fideyi taşır ve 10 tane ekler."""
        self.grains += 10
