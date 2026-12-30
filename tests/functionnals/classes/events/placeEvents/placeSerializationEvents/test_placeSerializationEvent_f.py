"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeSerializationEvents.placeSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceSerializationEvent
    target = PlaceTarget()