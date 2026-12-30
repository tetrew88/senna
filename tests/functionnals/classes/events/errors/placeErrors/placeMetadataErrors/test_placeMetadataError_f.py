"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.placeMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMetadataError
    target = PlaceTarget()