"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileDiffChecked
    target = JsonLogFileTarget()
