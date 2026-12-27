"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.failedUpdateLogFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFileTags
    target = LogFileTarget()
