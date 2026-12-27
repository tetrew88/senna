"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileLocked
    target = BytesLogFileTarget()
