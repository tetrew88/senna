"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedAnalyzeBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeBytesFile
    target = BytesFileTarget()
