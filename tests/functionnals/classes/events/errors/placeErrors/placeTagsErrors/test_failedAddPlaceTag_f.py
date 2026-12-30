"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.failedAddPlaceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddPlaceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddPlaceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddPlaceTag
    target = PlaceTarget()