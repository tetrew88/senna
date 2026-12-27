"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedLockBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockBytesFile
    target = BytesFileTarget()
