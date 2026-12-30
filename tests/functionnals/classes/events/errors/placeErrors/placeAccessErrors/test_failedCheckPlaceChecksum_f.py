"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.failedCheckPlaceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceChecksum
    target = PlaceTarget()