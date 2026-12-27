"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileCreationDatetime
    target = LogFileTarget()
