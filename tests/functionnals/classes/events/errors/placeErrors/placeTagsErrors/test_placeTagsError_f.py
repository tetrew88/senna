"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeTagsErrors.placeTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTagsError
    target = PlaceTarget()