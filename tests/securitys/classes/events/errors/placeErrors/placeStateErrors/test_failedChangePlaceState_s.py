"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedChangePlaceState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePlaceState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePlaceState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePlaceState
    target = PlaceTarget()