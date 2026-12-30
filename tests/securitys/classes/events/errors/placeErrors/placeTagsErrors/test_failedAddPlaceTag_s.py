"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedAddPlaceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddPlaceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddPlaceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddPlaceTag
    target = PlaceTarget()