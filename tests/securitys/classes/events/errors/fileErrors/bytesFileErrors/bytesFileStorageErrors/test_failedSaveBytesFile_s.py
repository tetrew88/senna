"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedSaveBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveBytesFile
    target = BytesFileTarget()
