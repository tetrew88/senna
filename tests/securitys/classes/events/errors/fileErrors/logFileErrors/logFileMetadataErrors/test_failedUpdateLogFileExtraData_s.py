"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFileExtraData
    target = LogFileTarget()
