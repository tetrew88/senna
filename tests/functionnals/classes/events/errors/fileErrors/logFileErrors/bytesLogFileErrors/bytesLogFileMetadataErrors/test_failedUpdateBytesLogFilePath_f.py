"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFilePath
    target = BytesLogFileTarget()
