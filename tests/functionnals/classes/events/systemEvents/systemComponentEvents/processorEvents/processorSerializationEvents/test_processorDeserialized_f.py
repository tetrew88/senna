"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorDeserialized
    target = ProcessorTarget()
