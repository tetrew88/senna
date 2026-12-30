"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceExpired
    target = PlaceTarget()