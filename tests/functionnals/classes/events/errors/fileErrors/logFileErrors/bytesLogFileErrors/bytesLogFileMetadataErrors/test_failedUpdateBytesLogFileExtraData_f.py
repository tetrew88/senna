"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFileExtraData
    target = BytesLogFileTarget()
