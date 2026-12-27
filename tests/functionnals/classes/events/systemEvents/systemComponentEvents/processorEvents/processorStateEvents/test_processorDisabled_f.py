"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorDisabled
    target = ProcessorTarget()
