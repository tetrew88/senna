"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileModificationDatetime
    target = LogFileTarget()
