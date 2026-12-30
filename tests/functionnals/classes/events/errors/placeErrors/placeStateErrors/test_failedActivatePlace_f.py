"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedActivatePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivatePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivatePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivatePlace
    target = PlaceTarget()