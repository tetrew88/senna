"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedGetJsonLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonLogFilePath
    target = JsonLogFileTarget()
