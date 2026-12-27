"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorSerializationEvent
    target = ProcessorTarget()
