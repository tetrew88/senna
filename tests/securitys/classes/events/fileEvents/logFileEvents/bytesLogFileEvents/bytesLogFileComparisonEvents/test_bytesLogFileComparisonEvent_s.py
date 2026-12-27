"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileComparisonEvent
    target = BytesLogFileTarget()
