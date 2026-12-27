"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFileDescription
    target = JsonLogFileTarget()
