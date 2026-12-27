"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFileDescription
    target = LogFileTarget()
