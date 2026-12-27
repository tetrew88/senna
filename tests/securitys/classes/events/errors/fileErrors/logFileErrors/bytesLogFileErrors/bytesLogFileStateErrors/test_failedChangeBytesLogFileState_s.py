"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeBytesLogFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeBytesLogFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeBytesLogFileState
    target = BytesLogFileTarget()
