"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedLockBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockBytesFile
    target = BytesFileTarget()
