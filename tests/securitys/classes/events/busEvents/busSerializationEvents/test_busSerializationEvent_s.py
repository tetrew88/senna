"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSerializationEvent
    target = BusTarget()
