"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedCheckPlaceConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaceConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaceConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaceConformity
    target = PlaceTarget()