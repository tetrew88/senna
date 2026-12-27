"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedCheckBytesFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileChecksum
    target = BytesFileTarget()
