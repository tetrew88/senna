"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileFormat import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileFormat_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileFormat

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileFormat
    target = BytesFileTarget()
