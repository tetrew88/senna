"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.bytesFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileMetadataError
    target = BytesFileTarget()
