"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.failedUpdateBytesLogFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFileSourceName
    target = BytesLogFileTarget()
