"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFileSourceName
    target = JsonLogFileTarget()
