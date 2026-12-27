"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckLogFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckLogFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckLogFileSymlink
    target = LogFileTarget()
