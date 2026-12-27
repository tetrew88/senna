"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedRenameBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameBytesFile
    target = BytesFileTarget()
