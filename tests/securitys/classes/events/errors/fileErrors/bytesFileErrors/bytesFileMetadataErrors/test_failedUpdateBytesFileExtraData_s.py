"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFileExtraData
    target = BytesFileTarget()
