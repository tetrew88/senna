"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedChangePlacePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePlacePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePlacePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePlacePriority
    target = PlaceTarget()