"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorPriorityChanged
    target = ProcessorTarget()
