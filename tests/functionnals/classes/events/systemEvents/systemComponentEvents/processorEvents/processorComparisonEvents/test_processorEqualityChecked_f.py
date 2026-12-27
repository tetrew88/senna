"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorEqualityChecked
    target = ProcessorTarget()
