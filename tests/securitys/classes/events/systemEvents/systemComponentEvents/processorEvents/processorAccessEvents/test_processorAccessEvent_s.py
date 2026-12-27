"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorAccessEvents.processorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorAccessEvent
    target = ProcessorTarget()
