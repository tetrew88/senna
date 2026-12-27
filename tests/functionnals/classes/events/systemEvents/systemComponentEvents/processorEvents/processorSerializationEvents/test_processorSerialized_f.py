"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorSerialized
    target = ProcessorTarget()
