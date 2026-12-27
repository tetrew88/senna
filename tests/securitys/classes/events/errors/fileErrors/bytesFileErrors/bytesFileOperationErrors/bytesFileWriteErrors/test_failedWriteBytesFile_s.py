"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.failedWriteBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteBytesFile
    target = BytesFileTarget()
