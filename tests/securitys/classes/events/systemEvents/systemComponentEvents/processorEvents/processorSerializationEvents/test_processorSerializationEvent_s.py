"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorSerializationEvent
    target = ProcessorTarget()
