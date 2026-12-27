"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileWritability
    target = BytesFileTarget()
