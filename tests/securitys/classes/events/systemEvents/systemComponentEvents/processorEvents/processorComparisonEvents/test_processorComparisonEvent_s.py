"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorComparisonEvents.processorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessorComparisonEvent
    target = ProcessorTarget()
