"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFileDescription
    target = BytesFileTarget()
