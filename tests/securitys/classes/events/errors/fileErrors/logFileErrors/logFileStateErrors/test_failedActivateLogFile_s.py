"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.failedActivateLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateLogFile
    target = LogFileTarget()
