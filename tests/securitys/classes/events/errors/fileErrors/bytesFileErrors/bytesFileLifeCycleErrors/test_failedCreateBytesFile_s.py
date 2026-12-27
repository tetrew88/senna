"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedCreateBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateBytesFile
    target = BytesFileTarget()
