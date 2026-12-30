"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedUnregisterPlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterPlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterPlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterPlace
    target = PlaceTarget()