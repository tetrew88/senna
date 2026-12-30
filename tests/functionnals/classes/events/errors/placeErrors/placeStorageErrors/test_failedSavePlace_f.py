"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStorageErrors.failedSavePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSavePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSavePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSavePlace
    target = PlaceTarget()