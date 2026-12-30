"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.placeAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceAccessError
    target = PlaceTarget()