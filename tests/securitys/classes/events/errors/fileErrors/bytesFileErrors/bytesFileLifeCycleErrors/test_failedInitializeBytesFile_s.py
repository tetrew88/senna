"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedInitializeBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeBytesFile
    target = BytesFileTarget()
