"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileComparisonEvent
    target = LogFileTarget()
