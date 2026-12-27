"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileEqualityChecked
    target = LogFileTarget()
