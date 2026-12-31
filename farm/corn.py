"""Corn: mısır sınıfı."""
from farm.crop import Crop


class Corn(Crop):
    """Bir mısır ekinini temsil eder."""

    def water(self):
        """Sular ve 10 tane ekler."""
        self.grains += 10
