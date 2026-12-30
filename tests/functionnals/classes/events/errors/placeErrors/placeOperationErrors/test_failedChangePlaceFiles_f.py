"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.failedChangePlaceFiles import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePlaceFiles_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePlaceFiles

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePlaceFiles
    target = PlaceTarget()