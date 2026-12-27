"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessSerializationEvent
    target = ProcessTarget()
