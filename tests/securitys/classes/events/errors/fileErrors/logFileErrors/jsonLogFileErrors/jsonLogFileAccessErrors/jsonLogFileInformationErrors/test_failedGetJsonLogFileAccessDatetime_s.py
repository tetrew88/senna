"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileAccessDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileAccessDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileAccessDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileAccessDatetime
    target = JsonLogFileTarget()
