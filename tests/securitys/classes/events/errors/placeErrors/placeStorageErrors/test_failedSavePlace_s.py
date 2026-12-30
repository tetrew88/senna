"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedSavePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSavePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSavePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSavePlace
    target = PlaceTarget()