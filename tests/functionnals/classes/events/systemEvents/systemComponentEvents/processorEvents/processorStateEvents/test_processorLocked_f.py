"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorLocked
    target = ProcessorTarget()
