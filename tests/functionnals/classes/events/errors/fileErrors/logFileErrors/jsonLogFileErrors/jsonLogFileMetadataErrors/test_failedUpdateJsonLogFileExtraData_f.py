"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileMetadataErrors.failedUpdateJsonLogFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFileExtraData
    target = JsonLogFileTarget()
