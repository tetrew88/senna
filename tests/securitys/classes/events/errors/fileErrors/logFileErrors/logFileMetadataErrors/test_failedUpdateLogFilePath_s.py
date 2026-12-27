"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFilePath
    target = LogFileTarget()
