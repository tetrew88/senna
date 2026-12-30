"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedUnregisterPlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterPlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterPlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterPlace
    target = PlaceTarget()