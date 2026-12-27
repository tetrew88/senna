"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorEqualityChecked
    target = ProcessorTarget()
