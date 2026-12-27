"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonLogFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonLogFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonLogFileDescription
    target = JsonLogFileTarget()
