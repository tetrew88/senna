"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileMetadataErrors.failedUpdateBytesFileSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesFileSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesFileSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesFileSourceName
    target = BytesFileTarget()
