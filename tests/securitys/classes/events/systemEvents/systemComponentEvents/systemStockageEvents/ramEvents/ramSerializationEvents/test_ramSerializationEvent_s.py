"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_ramSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RamSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RamSerializationEvent
    target = RamTarget()
