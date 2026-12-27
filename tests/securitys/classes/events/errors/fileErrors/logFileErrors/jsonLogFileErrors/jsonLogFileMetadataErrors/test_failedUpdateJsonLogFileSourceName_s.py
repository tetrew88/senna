"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFileSourceName
    target = JsonLogFileTarget()
