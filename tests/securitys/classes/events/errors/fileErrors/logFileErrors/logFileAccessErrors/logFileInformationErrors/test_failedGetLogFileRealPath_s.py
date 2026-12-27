"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileRealPath
    target = LogFileTarget()
