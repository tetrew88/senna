"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedGetLogFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetLogFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetLogFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetLogFilePermissions
    target = LogFileTarget()
