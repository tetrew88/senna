"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileStateErrors.failedUnlockJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockJsonLogFile
    target = JsonLogFileTarget()
