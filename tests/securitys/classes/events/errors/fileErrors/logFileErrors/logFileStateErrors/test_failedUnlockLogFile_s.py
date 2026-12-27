"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedUnlockLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockLogFile
    target = LogFileTarget()
