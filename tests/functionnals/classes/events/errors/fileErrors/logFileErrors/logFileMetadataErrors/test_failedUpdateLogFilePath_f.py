"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFilePath
    target = LogFileTarget()
