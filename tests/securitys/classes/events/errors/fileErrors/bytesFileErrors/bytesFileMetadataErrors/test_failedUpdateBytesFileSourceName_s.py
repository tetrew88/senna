"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFileSourceName
    target = BytesFileTarget()
