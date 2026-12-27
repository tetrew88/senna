"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedDisableBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableBytesFile
    target = BytesFileTarget()
