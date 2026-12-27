"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedLockLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockLogFile
    target = LogFileTarget()
