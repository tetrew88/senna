"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedLoadBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadBytesFile
    target = BytesFileTarget()
