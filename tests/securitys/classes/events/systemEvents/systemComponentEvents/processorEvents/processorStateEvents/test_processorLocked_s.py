"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorLocked
    target = ProcessorTarget()
