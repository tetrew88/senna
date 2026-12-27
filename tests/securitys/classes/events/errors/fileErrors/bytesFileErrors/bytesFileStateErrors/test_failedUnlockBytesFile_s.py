"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedUnlockBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockBytesFile
    target = BytesFileTarget()
