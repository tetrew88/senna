"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedUpdateBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateBytesLogFile
    target = BytesLogFileTarget()
