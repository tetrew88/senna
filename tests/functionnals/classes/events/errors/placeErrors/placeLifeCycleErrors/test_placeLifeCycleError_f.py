"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.placeLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceLifeCycleError
    target = PlaceTarget()