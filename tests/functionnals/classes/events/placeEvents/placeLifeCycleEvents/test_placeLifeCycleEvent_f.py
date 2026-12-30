"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceLifeCycleEvent
    target = PlaceTarget()