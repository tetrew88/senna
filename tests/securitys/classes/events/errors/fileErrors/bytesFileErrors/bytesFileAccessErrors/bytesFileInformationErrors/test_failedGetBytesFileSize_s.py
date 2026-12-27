"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileSize import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileSize_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileSize

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileSize
    target = BytesFileTarget()
