"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramSerializationEvents.ramSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamSerializationEvent
    target = RamTarget()
