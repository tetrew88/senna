"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedLockPlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockPlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockPlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockPlace
    target = PlaceTarget()