"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.failedCheckPlaceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaceChecksum
    target = PlaceTarget()