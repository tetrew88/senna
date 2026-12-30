"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.placeAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceAccessError
    target = PlaceTarget()