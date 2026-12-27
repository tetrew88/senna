"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFileExtraData
    target = LogFileTarget()
