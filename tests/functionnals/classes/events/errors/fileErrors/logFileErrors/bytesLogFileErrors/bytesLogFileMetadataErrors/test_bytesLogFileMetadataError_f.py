"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileMetadataErrors.bytesLogFileMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileMetadataError
    target = BytesLogFileTarget()
