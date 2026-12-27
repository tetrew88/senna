"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileExecutability
    target = BytesFileTarget()
