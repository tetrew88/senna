"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorUnlocked
    target = ProcessorTarget()
