"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedDeserializeBytesFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeBytesFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeBytesFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeBytesFile
    target = BytesFileTarget()
