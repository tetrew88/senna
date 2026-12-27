"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedUpdateJsonLogFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFileTags
    target = JsonLogFileTarget()
