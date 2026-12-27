"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileEqualityChecked
    target = BytesLogFileTarget()
