"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.invalidPlaceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidPlaceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidPlaceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidPlaceChecksum
    target = PlaceTarget()