"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorDiffChecked
    target = ProcessorTarget()
