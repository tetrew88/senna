"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceDescription
    target = PlaceTarget()