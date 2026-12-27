"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBytesLogFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBytesLogFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBytesLogFilePriority
    target = BytesLogFileTarget()
