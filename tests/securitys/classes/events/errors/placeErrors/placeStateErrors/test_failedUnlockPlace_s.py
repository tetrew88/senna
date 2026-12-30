"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedUnlockPlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockPlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockPlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockPlace
    target = PlaceTarget()