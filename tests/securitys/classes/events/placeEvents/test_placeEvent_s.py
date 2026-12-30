"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceEvent
    target = PlaceTarget()