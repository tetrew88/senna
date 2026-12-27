"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorEvent
    target = ProcessorTarget()
