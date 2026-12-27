"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.failedCheckBytesFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckBytesFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckBytesFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckBytesFileChecksum
    target = BytesFileTarget()
