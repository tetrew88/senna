"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedComputeBytesFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeBytesFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeBytesFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeBytesFileChecksum
    target = BytesFileTarget()
