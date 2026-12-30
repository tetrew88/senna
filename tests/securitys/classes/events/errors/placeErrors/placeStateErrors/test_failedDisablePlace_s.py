"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedDisablePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisablePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisablePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisablePlace
    target = PlaceTarget()