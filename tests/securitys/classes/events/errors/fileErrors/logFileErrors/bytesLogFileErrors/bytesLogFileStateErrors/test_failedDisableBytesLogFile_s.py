"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedDisableBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableBytesLogFile
    target = BytesLogFileTarget()
