"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFileExtraData
    target = JsonLogFileTarget()
