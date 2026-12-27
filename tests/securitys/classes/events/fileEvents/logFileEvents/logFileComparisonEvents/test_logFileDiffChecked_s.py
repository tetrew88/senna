"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileDiffChecked
    target = LogFileTarget()
