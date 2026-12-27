"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileDiffChecked
    target = BytesLogFileTarget()
