"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedCheckBytesLogFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckBytesLogFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckBytesLogFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckBytesLogFileSymlink
    target = BytesLogFileTarget()
