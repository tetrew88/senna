"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedUnlockBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockBytesFile
    target = BytesFileTarget()
