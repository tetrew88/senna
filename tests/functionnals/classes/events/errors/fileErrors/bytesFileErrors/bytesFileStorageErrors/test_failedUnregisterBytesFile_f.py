"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedUnregisterBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterBytesFile
    target = BytesFileTarget()
