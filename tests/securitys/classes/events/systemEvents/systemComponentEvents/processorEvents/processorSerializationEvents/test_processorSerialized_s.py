"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorSerialized
    target = ProcessorTarget()
