"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileExistence
    target = LogFileTarget()
