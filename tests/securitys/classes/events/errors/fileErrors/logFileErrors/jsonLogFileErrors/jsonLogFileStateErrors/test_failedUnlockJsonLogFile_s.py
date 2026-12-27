"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedUnlockJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockJsonLogFile
    target = JsonLogFileTarget()
