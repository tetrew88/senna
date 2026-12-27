"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedActivateBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateBytesLogFile
    target = BytesLogFileTarget()
