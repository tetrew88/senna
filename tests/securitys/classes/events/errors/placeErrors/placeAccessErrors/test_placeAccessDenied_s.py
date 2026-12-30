"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.placeAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceAccessDenied
    target = PlaceTarget()