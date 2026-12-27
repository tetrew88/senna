"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedGetBytesFileRealPath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetBytesFileRealPath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetBytesFileRealPath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetBytesFileRealPath
    target = BytesFileTarget()
