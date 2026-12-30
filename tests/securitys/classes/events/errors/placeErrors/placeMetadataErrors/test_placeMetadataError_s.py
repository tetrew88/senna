"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.placeMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMetadataError
    target = PlaceTarget()