"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedLockJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockJsonLogFile
    target = JsonLogFileTarget()
