"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFilePath
    target = JsonLogFileTarget()
