"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorUnlocked
    target = ProcessorTarget()
