"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedUpdateBytesLogFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFileTags
    target = BytesLogFileTarget()
