"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorDiffChecked
    target = ProcessorTarget()
