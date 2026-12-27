"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedDisableBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableBytesLogFile
    target = BytesLogFileTarget()
