"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileComparisonEvent
    target = LogFileTarget()
