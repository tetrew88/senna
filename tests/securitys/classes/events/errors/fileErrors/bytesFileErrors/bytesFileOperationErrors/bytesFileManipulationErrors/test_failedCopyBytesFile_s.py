"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedCopyBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyBytesFile
    target = BytesFileTarget()
