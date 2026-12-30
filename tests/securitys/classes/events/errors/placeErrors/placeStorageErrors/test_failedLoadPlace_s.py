"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedLoadPlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadPlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadPlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadPlace
    target = PlaceTarget()