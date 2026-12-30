"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedUnlockPlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockPlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockPlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockPlace
    target = PlaceTarget()