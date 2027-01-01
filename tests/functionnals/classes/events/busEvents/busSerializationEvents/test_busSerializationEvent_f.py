"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_busSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusSerializationEvent
    target = BusTarget()
