"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileCreationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileCreationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileCreationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileCreationDatetime
    target = JsonLogFileTarget()
