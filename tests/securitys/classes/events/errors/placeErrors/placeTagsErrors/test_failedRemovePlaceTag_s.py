"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedRemovePlaceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemovePlaceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemovePlaceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemovePlaceTag
    target = PlaceTarget()