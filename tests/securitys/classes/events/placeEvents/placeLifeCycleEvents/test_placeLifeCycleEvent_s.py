"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceLifeCycleEvent
    target = PlaceTarget()