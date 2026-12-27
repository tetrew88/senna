"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileAccessErrors.bytesFileInformationErrors.failedCheckBytesFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesFileReadability
    target = BytesFileTarget()
