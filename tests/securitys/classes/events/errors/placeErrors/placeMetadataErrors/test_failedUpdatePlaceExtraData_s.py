"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceExtraData
    target = PlaceTarget()