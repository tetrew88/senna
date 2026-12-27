"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileComparisonEvent
    target = JsonLogFileTarget()
