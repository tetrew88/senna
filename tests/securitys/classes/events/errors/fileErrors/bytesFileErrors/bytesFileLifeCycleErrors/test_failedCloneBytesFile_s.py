"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileLifeCycleErrors.failedCloneBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneBytesFile
    target = BytesFileTarget()
