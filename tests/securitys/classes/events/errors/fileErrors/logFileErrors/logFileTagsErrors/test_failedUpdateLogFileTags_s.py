"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedUpdateLogFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFileTags
    target = LogFileTarget()
