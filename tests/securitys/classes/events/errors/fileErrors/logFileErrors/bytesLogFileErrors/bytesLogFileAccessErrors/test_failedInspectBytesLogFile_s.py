"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedInspectBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectBytesLogFile
    target = BytesLogFileTarget()
