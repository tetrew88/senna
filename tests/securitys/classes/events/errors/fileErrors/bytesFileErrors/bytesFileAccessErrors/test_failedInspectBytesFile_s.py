"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedInspectBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectBytesFile
    target = BytesFileTarget()
