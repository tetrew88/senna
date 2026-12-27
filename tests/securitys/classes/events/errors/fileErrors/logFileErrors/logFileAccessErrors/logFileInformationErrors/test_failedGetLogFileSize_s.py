"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileSize
    target = LogFileTarget()
