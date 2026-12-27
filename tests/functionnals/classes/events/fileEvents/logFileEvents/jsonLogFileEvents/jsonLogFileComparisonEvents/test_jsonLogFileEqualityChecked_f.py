"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileComparisonEvents.jsonLogFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileEqualityChecked
    target = JsonLogFileTarget()
