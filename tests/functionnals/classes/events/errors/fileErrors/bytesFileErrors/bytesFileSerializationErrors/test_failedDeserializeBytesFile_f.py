"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedDeserializeBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeBytesFile
    target = BytesFileTarget()
