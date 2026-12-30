"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedUpdatePlaceTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceTags
    target = PlaceTarget()