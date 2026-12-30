"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceUpdated
    target = PlaceTarget()