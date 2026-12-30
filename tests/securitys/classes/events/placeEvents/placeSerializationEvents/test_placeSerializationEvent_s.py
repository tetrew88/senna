"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceSerializationEvent
    target = PlaceTarget()