"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorStateChanged
    target = ProcessorTarget()
