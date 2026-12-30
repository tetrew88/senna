"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeOperationErrors.placeNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceNotFound
    target = PlaceTarget()