"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.placeExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceExpiredError
    target = PlaceTarget()