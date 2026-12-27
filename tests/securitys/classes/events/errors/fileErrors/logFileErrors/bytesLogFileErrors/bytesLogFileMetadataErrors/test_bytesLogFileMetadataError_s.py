"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.bytesLogFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileMetadataError
    target = BytesLogFileTarget()
