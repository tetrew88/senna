"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStateEvents.processorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorDisabled
    target = ProcessorTarget()
