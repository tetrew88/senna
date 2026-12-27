"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileEqualityChecked
    target = BytesLogFileTarget()
