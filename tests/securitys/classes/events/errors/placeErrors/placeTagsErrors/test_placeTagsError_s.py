"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.placeTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTagsError
    target = PlaceTarget()