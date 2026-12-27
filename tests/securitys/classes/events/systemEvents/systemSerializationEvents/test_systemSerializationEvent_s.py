"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemSerializationEvent
    target = SystemTarget()
