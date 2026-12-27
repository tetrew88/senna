"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedLockLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockLogFile
    target = LogFileTarget()
