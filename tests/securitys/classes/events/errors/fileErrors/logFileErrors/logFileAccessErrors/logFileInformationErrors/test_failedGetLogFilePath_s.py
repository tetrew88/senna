"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFilePath
    target = LogFileTarget()
