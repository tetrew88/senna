"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileSerializationErrors.failedSerializeBytesFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeBytesFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeBytesFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeBytesFile
    target = BytesFileTarget()
