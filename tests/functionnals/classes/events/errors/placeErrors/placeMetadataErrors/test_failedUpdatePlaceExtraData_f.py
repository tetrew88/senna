"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceExtraData
    target = PlaceTarget()