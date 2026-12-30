"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceCreated
    target = PlaceTarget()