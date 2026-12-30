"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceError
    target = PlaceTarget()