"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileSaved
    target = BytesLogFileTarget()
