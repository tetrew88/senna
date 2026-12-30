"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.invalidPlaceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidPlaceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidPlaceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidPlaceChecksum
    target = PlaceTarget()