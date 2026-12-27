"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.failedAppendBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendBytesFile
    target = BytesFileTarget()
