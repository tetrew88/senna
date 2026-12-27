"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBytesLogFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBytesLogFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBytesLogFileState
    target = BytesLogFileTarget()
