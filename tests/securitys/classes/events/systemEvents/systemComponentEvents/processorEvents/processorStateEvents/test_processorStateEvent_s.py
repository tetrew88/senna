"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorStateEvent
    target = ProcessorTarget()
