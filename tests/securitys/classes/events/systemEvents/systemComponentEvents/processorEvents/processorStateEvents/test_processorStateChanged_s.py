"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorStateChanged
    target = ProcessorTarget()
