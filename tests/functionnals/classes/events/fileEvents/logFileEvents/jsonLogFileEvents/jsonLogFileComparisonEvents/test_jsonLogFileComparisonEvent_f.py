"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileComparisonEvent
    target = JsonLogFileTarget()
