"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.bytesFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileMetadataError
    target = BytesFileTarget()
