"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedUnregisterBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterBytesFile
    target = BytesFileTarget()
