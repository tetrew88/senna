"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedDisablePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisablePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisablePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisablePlace
    target = PlaceTarget()