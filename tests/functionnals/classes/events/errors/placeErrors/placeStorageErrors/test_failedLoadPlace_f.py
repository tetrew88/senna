"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedLoadPlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadPlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadPlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadPlace
    target = PlaceTarget()