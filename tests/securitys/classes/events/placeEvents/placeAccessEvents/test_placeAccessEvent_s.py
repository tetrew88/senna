"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceAccessEvent
    target = PlaceTarget()