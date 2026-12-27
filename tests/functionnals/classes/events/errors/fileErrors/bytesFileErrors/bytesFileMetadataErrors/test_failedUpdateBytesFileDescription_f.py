"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFileDescription
    target = BytesFileTarget()
