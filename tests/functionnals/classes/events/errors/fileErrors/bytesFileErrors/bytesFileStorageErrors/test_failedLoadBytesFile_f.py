"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedLoadBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadBytesFile
    target = BytesFileTarget()
