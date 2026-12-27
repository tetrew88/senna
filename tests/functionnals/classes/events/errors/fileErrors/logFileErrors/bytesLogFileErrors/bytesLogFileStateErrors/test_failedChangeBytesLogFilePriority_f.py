"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeBytesLogFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeBytesLogFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeBytesLogFilePriority
    target = BytesLogFileTarget()
