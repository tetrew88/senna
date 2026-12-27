"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessComparisonEvent
    target = ProcessTarget()
