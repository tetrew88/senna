"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileMetadataErrors.failedUpdateLogFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateLogFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateLogFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateLogFileSourceName
    target = LogFileTarget()
