"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedUpdatePlaceTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceTags
    target = PlaceTarget()