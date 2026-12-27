"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorOverloaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorOverloaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorOverloaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorOverloaded
    target = ProcessorTarget()
