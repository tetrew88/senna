"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedLockPlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockPlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockPlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockPlace
    target = PlaceTarget()