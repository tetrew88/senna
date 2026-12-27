"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedDisableLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableLogFile
    target = LogFileTarget()
