"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverloaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorOverloaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorOverloaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorOverloaded
    target = ProcessorTarget()
