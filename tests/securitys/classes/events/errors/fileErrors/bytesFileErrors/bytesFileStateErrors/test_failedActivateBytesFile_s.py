"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedActivateBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateBytesFile
    target = BytesFileTarget()
