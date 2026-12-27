"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.failedMoveBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveBytesFile
    target = BytesFileTarget()
