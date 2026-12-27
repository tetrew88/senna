"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFileDirectory
    target = LogFileTarget()
