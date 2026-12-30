"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceStateEvent
    target = PlaceTarget()