"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorDeserialized
    target = ProcessorTarget()
