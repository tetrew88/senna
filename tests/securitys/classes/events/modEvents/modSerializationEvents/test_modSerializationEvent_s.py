"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModSerializationEvent
    target = ModTarget()
