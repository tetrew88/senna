"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedActivateBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateBytesLogFile
    target = BytesLogFileTarget()
