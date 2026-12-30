"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedRegisterPlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterPlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterPlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterPlace
    target = PlaceTarget()