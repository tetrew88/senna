"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFileDescription
    target = BytesLogFileTarget()
