"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFileSourceName
    target = LogFileTarget()
