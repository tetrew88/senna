"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedUnlockLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockLogFile
    target = LogFileTarget()
