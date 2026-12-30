"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceSourceName
    target = PlaceTarget()