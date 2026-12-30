"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.placeLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceLifeCycleError
    target = PlaceTarget()