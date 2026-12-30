"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedRemovePlaceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemovePlaceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemovePlaceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemovePlaceTag
    target = PlaceTarget()