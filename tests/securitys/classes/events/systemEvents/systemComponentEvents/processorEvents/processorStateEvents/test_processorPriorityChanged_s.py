"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorPriorityChanged
    target = ProcessorTarget()
