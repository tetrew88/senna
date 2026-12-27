"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessorComparisonEvent
    target = ProcessorTarget()
