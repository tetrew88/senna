"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedChangePlaceDimensions import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePlaceDimensions_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePlaceDimensions

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePlaceDimensions
    target = PlaceTarget()