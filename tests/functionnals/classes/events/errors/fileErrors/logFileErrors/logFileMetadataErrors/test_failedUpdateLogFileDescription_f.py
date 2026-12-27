"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFileDescription
    target = LogFileTarget()
