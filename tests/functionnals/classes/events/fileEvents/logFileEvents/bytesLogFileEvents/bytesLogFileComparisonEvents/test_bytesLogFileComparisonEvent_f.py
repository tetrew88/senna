"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileComparisonEvents.bytesLogFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileComparisonEvent
    target = BytesLogFileTarget()
