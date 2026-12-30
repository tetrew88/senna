"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceSourceName
    target = PlaceTarget()