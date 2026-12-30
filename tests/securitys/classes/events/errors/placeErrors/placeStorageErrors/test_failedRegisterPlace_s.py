"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedRegisterPlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterPlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterPlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterPlace
    target = PlaceTarget()