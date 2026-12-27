"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileExistence
    target = BytesFileTarget()
