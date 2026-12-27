"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileTagsErrors.failedUpdateJsonLogFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFileTags
    target = JsonLogFileTarget()
