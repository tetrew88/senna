"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedUpdateBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFile
    target = BytesFileTarget()
