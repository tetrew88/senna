"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileSymlink
    target = BytesFileTarget()
