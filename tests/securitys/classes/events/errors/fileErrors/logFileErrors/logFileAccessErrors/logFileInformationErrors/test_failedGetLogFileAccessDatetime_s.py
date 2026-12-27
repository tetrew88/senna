"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileAccessDatetime
    target = LogFileTarget()
