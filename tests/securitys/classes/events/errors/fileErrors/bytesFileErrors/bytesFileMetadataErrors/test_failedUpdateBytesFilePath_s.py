"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesFilePath
    target = BytesFileTarget()
