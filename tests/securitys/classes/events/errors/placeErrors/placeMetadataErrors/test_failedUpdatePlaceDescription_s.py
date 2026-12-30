"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceDescription
    target = PlaceTarget()