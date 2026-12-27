"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFileSize
    target = JsonLogFileTarget()
