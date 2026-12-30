"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedChangePlaceState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePlaceState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePlaceState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePlaceState
    target = PlaceTarget()