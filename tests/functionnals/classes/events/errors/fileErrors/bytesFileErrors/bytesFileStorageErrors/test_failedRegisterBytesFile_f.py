"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStorageErrors.failedRegisterBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterBytesFile
    target = BytesFileTarget()
