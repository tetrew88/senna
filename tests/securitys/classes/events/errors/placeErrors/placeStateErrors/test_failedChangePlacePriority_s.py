"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedChangePlacePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePlacePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePlacePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePlacePriority
    target = PlaceTarget()