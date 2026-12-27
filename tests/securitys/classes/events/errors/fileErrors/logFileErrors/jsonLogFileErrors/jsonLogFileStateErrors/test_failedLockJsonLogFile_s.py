"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedLockJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockJsonLogFile
    target = JsonLogFileTarget()
