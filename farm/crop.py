"""Crop: tüm ekinlerin ortak ebeveyn sınıfı."""
# pylint: disable=too-few-public-methods


class Crop:
    """Bir ekini temsil eder."""

    def __init__(self):
        self.grains = 0

    def ripe(self):
        """Tane sayısı en az 15 ise True döner."""
        return self.grains >= 15
