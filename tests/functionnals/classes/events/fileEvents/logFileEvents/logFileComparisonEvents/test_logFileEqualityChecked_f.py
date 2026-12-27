"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileComparisonEvents.logFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileEqualityChecked
    target = LogFileTarget()
