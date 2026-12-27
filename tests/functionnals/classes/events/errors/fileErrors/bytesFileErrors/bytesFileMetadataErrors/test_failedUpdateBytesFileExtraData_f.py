"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFileExtraData
    target = BytesFileTarget()
