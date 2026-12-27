"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedSaveBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveBytesFile
    target = BytesFileTarget()
