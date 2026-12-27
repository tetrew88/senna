"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedSerializeBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeBytesFile
    target = BytesFileTarget()
