"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.placeExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceExpiredError
    target = PlaceTarget()