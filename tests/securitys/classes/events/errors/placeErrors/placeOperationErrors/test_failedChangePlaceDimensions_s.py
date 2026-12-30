"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedChangePlaceDimensions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePlaceDimensions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePlaceDimensions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePlaceDimensions
    target = PlaceTarget()