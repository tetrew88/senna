"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.failedInspectBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectBytesLogFile
    target = BytesLogFileTarget()
