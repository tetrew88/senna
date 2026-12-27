"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedReadBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadBytesFile
    target = BytesFileTarget()
