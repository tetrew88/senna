"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processComparisonEvents.processComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessComparisonEvent
    target = ProcessTarget()
