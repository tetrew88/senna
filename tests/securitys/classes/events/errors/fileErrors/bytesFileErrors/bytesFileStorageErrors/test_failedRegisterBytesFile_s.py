"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedRegisterBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterBytesFile
    target = BytesFileTarget()
